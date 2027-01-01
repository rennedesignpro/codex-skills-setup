---
name: codex-3d-builds
description: Criar e editar objetos físicos por descrição, desenho, foto com escala ou STEP. Use para CAD paramétrico, protótipos, encaixes, conjuntos, vistas explodidas e arquivos STL, STEP ou 3MF para impressão 3D e Bambu Studio. Para simples orçamento ou exibição no site, use a ferramenta específica.
---

Trabalhe em mm. Extraia restrições funcionais, cotas externas, interfaces e orientação. Peça apenas medidas indispensáveis ao encaixe que faltarem. Diferencie medidas fornecidas de estimativas. Para ideias abertas, avance com premissas editáveis.

Crie um arquivo Python por revisão no projeto. Use CadQuery e parâmetros nomeados no início. Defina parts como dicionário de nomes únicos simples para sólidos ou Workplanes em posição de montagem. Um sólido conectado por entrada. Exemplo em scripts/exemplo.py. Para STEP use cq.importers.importStep e separe os sólidos. Para STL/3MF de terceiros, confirme a unidade e use trimesh diretamente. Preserve originais. Revise qualquer código externo antes de executar.

Execute no PowerShell com uma pasta de saída nova, a partir do projeto:
~~~powershell
$py = "$HOME/.codex/venvs/codex-3d-builds/Scripts/python.exe"
& $py "$HOME/.codex/skills/codex-3d-builds/scripts/build.py" ./modelo.py ./rev01
~~~
Ambiente Python 3.12 com cadquery, trimesh, networkx, lxml e plotly. O HTML local permite girar, ampliar, ocultar peças pela legenda e separar o conjunto. Cada arquivo de fabricação contém uma peça. O 3MF é geometria, sem perfil de fatiamento. A origem Z da malha é ajustada à mesa. O STEP mantém a posição de montagem.

Compare o relatório com as cotas pedidas. Confira furos, espessuras e folga por lado no código. Para mecanismos, amostre posições do curso e calcule interseções em cada uma. A verificação automática cobre somente a pose fornecida. Para cortes solicitados, use interseção com uma caixa em cópia separada. Não infira resistência física de malha fechada ou de ausência de colisões. Informe limites de qualquer estimativa e solicite revisão técnica em aplicações críticas.

Entregue prévia, fontes editáveis, arquivos solicitados e, para conjuntos, lista de peças, ferragens e ordem de montagem. Sugira orientação, apoios, teste de encaixe e conferência no fatiador conforme material, bico e impressora conhecidos. Não declare fatiado ou impresso sem verificar. Em revisões preserve parâmetros não alterados e compare dimensões antes e depois.

