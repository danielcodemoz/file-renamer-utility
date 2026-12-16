# Normalizar nomes de ficheiros

**Demo ao vivo:** [https://danielcodemoz.github.io/file-renamer-utility/](https://danielcodemoz.github.io/file-renamer-utility/)

Laboratório de Daniel Marcos (Maputo) — não é um produto de cliente. Pré-visualiza e aplica regras combináveis aos nomes de ficheiros: slugify, procurar/substituir, numeração `001`, `002`…, maiúsculas/minúsculas, prefixo, sufixo e extensão.

## Ferramenta web

Cola uma lista de nomes, escolhe ficheiros ou larga-os na página. **Só se lê o nome** (e, se pedires, a data de modificação) — o conteúdo nunca é carregado nem enviado. «Desambiguar duplicados» acrescenta `-2`, `-3`… antes da extensão. A tabela desliza em ecrãs estreitos.

- Modos combináveis (barra de opções)
- Contagem de ficheiros e de nomes que realmente mudam
- Tabela original | novo | estado
- Copiar nomes novos
- Descarregar o mapeamento em TSV/txt (`original` + tab + `novo`)
- Estado vazio e botão de exemplos

## CLI (Python)

O script `file_renamer.py` aplica as mesmas regras e **renomeia de verdade** os ficheiros duma pasta. Se dois ficheiros do mesmo lote ficarem com o mesmo nome, nenhum deles é renomeado. Usa `--simular` para ver o mapeamento sem escrever. `python test_renamer.py` cobre a colisão e a simulação.

```bash
python file_renamer.py --help
python file_renamer.py ./fotos --simular
python file_renamer.py ./docs --prefixo 2026_ --numeracao --sufixo _v1
python file_renamer.py ./docs --procurar " " --substituir _ --caso minusculas --manter-ext
```

- Portfólio: [danielpro.dev](https://danielpro.dev)
- Código: [github.com/danielcodemoz/file-renamer-utility](https://github.com/danielcodemoz/file-renamer-utility)

Autor: Daniel Marcos, Maputo.
