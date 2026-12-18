# KG Convites · Convites digitais

Um único repositório de trabalho, um projeto de hospedagem e um endereço para cada convite. A raiz é uma página neutra da KG, não um convite.

## Estrutura

```text
convites-kg/
├── index.html                    página inicial da KG
├── 404.html                      endereço não encontrado
├── _redirects                    compatibilidade com links antigos
├── casamentowesleyemaysa/         entregue — não alterar
├── melissa1ano/
│   ├── index.html
│   ├── preview.jpg
│   └── music.mp3
└── save-the-date/
    ├── index.html
    └── mídias do próprio convite
```

## Como publicar um convite novo

1. Prepare uma pasta com um nome único, em letras minúsculas, sem espaços nem acentos (ex.: `alice-5-anos`).
2. Dentro dela, coloque o arquivo principal com o nome exato `index.html` e todas as imagens, músicas e vídeos usados por ele. Não envie o ZIP fechado, nem crie outra pasta desnecessária dentro dessa pasta.
3. Use os nomes exatos dos arquivos no HTML, inclusive maiúsculas e minúsculas. Prefira caminhos relativos (ex.: `preview.jpg`, `music.mp3`).
4. No GitHub, abra este repositório e envie a pasta em uma branch de trabalho. Se estiver usando Add file > Upload files, envie os arquivos para dentro da pasta; não substitua o `index.html` da raiz.
5. Abra um pull request e aguarde a prévia do Cloudflare Pages, se estiver configurada. Teste em um celular: abertura, imagens, música, vídeo, botões, localização e confirmação de presença.
6. Depois de aprovar a prévia, integre a alteração em `main`. Confira o deployment de produção no Cloudflare e abra o endereço real antes de entregar.
7. O padrão do endereço é `https://digital.kgconvites.com.br/nome-da-pasta/`. Copie esse endereço, não a URL do GitHub ou da prévia.

**Não crie outro repositório, outro projeto Cloudflare ou outro domínio para cada cliente.**

## Prévia no WhatsApp

Nos convites novos, configure o título, a descrição, o `og:image` (endereço HTTPS completo da imagem) e o `og:url` (endereço HTTPS completo do convite). Teste a prévia antes de entregar.

## Endereços

- Casamento entregue (preservado): https://digital.kgconvites.com.br/casamentowesleyemaysa/
- Melissa (endereço planejado; validar após publicação): https://digital.kgconvites.com.br/melissa1ano/
- Save the Date (endereço planejado; validar após publicação): https://digital.kgconvites.com.br/save-the-date/

Melissa: HTML e mídias originais preservados. O HTML contém imagens embutidas e som gerado por código; o arquivo music.mp3 e a imagem preview.jpg estão disponíveis, mas ainda não foram vinculados ao HTML.

## Hospedagem

Configuração desejada no projeto **Cloudflare Pages** existente (confirmar antes de aplicar):
- Repositório: `kgconvites/convites-kg`.
- Branch de produção: `main`.
- Framework: nenhum (site estático).
- Comando de build: vazio (ou `exit 0` se exigido).
- Diretório de saída: raiz (`.`).
- Domínio personalizado: `digital.kgconvites.com.br`, sem alteração.
- Prévias de branches: habilitadas para testar antes de publicar.

Não exclua ou desconecte o projeto atualmente em produção antes de verificar a configuração, o casamento e os endereços antigos.

## Cuidados

- Não renomeie nem apague convites já entregues.
- Se o link estiver errado, mantenha compatibilidade via `_redirects`. A página `404.html` evita servir um convite errado para uma rota inexistente.
- Não coloque senhas, tokens, documentos ou dados pessoais desnecessários neste repositório público.
- O conteúdo anterior à organização está na branch `backup/pre-faxina-2026-12-18`. O repositório antigo `convites-digitais` deve permanecer intacto até a migração ser testada; depois poderá ser arquivado.
