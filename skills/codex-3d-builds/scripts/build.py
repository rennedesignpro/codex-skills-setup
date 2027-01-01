"""Build a reviewed CadQuery model into a new output folder."""
import sys, runpy, re, json
from pathlib import Path
import cadquery as cq
import numpy as np
import trimesh
import plotly.graph_objects as go

source, dest = map(Path, sys.argv[1:])
parts = runpy.run_path(str(source))["parts"]
if not parts or len(set(n.casefold() for n in parts)) != len(parts):
    raise ValueError("Confira os nomes das peças")
solids = {}
for name, obj in parts.items():
    if not re.fullmatch(r"[\w-]+", name):
        raise ValueError(name)
    if isinstance(obj, cq.Workplane):
        obj = cq.Compound.makeCompound(obj.vals())
    if len(obj.Solids()) != 1 or not obj.isValid():
        raise ValueError("Sólido inválido ou desconectado: "+name)
    solid = obj.Solids()[0]
    for other, shape in solids.items():
        if solid.intersect(shape).Volume() > 1e-5:
            raise ValueError(f"Interferência entre {name} e {other}")
    solids[name] = solid

dest.mkdir(parents=True)
fig = go.Figure()
report = {}
for name, solid in solids.items():
    step = str(dest / (name+".step"))
    solid.exportStep(step)
    readback = cq.importers.importStep(step).val()
    if not readback.isValid() or not np.isclose(readback.Volume(),solid.Volume(),rtol=1e-5):
        raise ValueError("STEP divergente: "+name)
    v, f = solid.tessellate(0.03, 0.1)
    mesh = trimesh.Trimesh([p.toTuple() for p in v], f)
    if not mesh.is_volume or mesh.body_count != 1:
        raise ValueError("Malha inválida: "+name)
    x,y,z = mesh.vertices.T
    i,j,k = mesh.faces.T
    fig.add_mesh3d(x=x.tolist(),y=y.tolist(),z=z.tolist(),i=i,j=j,k=k,
        color=["#08a8cc","#f79928","#d44579","#475983"][len(report)%4],
        name=name,showlegend=True,flatshading=True,
        hovertemplate="X %{x:.2f} · Y %{y:.2f} · Z %{z:.2f} mm")
    mesh.apply_translation([0,0,-mesh.bounds[0,2]])
    mesh.units = "mm"
    for ext in ("stl","3mf"):
        path = dest / (name+"."+ext)
        mesh.export(str(path))
        check = trimesh.load_mesh(str(path))
        if not check.is_volume or not np.allclose(check.extents, mesh.extents,atol=.002) or not np.isclose(check.volume, solid.Volume(),rtol=.005):
            raise ValueError("Confira "+str(path))
    report[name] = dict(mm=mesh.extents.round(3).tolist(),cm3=round(solid.Volume()/1000,3))
buttons = []
if len(parts)>1:
    offset = 0
    exploded = []
    for t in fig.data:
        offset += max(t.z) - min(t.z) + 10
        exploded.append((np.array(t.z)-max(t.z)+offset).tolist())
    for label,zs in [("Montado",[list(t.z) for t in fig.data]),("Explodido",exploded)]:
        buttons.append(dict(label=label,method="restyle",args=[dict(z=zs)]))
fig.update_layout(title=dict(text=source.stem+" · mm",x=.05,y=.97),margin=dict(l=10,r=10,t=112,b=45),legend=dict(orientation="h",y=-.04),scene=dict(aspectmode="data",camera_projection_type="orthographic"),
    updatemenus=[dict(type="buttons",direction="right",buttons=buttons,x=0,xanchor="left",y=1,yanchor="bottom")] if buttons else [])
fig.write_html(str(dest/"modelo.html"),include_plotlyjs=True,config=dict(displaylogo=False,scrollZoom=True))
(dest/"medidas.json").write_text(json.dumps(report,indent=2),encoding="utf8")
print(report)

html = dest / "modelo.html"
style = '<meta name="viewport" content="width=device-width,initial-scale=1"><style>@media(max-width:650px){.plotly-graph-div{max-height:calc(90vw + 145px);margin: auto}}</style>'
html.write_text(html.read_text(encoding="utf8").replace("</head>",style+"</head>",1),encoding="utf8")
