# KG Convites · Manual de publicação

**Um repositório, um domínio e uma pasta por convite.**  
Repositório oficial: `kgconvites/convites-kg`.  
Domínio: `https://digital.kgconvites.com.br/`.

## Como criar um convite

1. Prepare uma pasta única, por exemplo `alice-5-anos` (minúsculas, sem espaços ou acentos).
2. Coloque dentro dela `index.html`, `config.json` e todas as mídias usadas. Use caminhos relativos e nomes idênticos aos arquivos. Comece copiando o modelo interno `scripts/modelo-convite/`; adapte o HTML à arte do projeto e edite os dados do evento no JSON.
3. Para a prévia do WhatsApp, prefira um único arquivo `preview.jpg`, `preview.png`, `preview.webp` ou `preview.jpeg`, na pasta do convite ou em `imagens/`. Informe `media.preview` e `sharing.title` / `sharing.description` no JSON; a automação gera as metatags estáticas para novos convites. Se houver música, informe `media.music` e faça a reprodução começar apenas após a interação do convidado.
4. Teste a prévia do convite antes de publicar. Peça uma prévia funcional ao assistente ou use um servidor local; abrir o arquivo HTML diretamente pode impedir a leitura do JSON.
5. No GitHub, selecione `main` (a versão principal), clique em **Add file → Upload files**, envie a pasta inteira e confirme **Commit changes** na `main`. Não substitua a página `index.html` da raiz. Não é necessário criar outra branch ou abrir pull request para a rotina de convites.
6. Com a arte e os dados aprovados, use a publicação manual descrita abaixo. O único workflow, **Publicar KG Convites**, valida os arquivos antes de publicar. Se houver erro, nada é publicado; corrija e tente novamente.
7. Confira envelope, vídeo, música, localização, confirmação de presença, presentes e compartilhamento no celular antes de entregar.

**Importante:** salvar arquivos na `main` não publica automaticamente, mas cada publicação manual inclui o estado completo da `main`. Trabalhe em um convite de cada vez ou garanta que todas as mudanças pendentes estejam aprovadas antes de publicar.

## Separação do HTML e JSON

- `index.html`: arte, estilos, animações, pop-ups e lógica de interação.
- `config.json`: a identidade do convite. Guarda nome, data, horário, local, links de localização e confirmação, telefone/WhatsApp quando utilizado pelo HTML, música e imagem de compartilhamento (`schemaVersion: 1`). O modelo interno apresenta os campos disponíveis.
- Use `fetch('./config.json')` e preencha o conteúdo com `textContent` e atributos. Não coloque segredos ou dados privados no JSON: ele faz parte do convite público.
- As metatags de compartilhamento são estáticas no HTML publicado; a automação usa o JSON nos convites novos. Mídias continuam em arquivos locais relativos à pasta.
- O convite Melissa já usa JSON para seus dados operacionais e toca a música existente ao abrir. Textos e artes específicos de convites antigos permanecem preservados; o casamento entregue não é migrado.

## Dica importante ao atualizar um convite

Substitua o arquivo **index.html** na pasta existente pelo novo arquivo com o mesmo nome exato. Se o navegador baixar como `index (23).html`, renomeie no computador antes de enviar. Não apague o index anterior separadamente. Salve os arquivos na main e publique manualmente após aprovar. A própria publicação executa os testes antes de colocar no ar.

## Publicação manual

- No GitHub, acesse **Actions → Publicar KG Convites → Run workflow**.
- Escolha `main` e confirme **Run workflow**.
- A automação valida os arquivos, prepara o pacote, otimiza prévias de convites novos (quando a imagem segue o padrão) e publica no Pages existente.
- Aguarde o status verde e confira o link real no celular antes de entregar.
- Alternativa para a assistente técnica: um commit em `main` com a mensagem exata `release: publicar KG Convites` autoriza uma publicação. Commits comuns não publicam.

O endereço do novo convite será `https://digital.kgconvites.com.br/nome-da-pasta/`.

## Estrutura

- `index.html`: página neutra KG.
- `404.html`: endereço inválido.
- `_redirects`: compatibilidade com links antigos.
- `casamentowesleyemaysa/`, `melissa1ano/`, `save-the-date/`: convites existentes.
- `scripts/` e `tests/`: ferramentas de validação.
- `.github/workflows/publicar.yml`: única automação, com validação e publicação manual.

## Proteções

- O casamento entregue é protegido pelo identificador Git de sua pasta. Uma alteração na pasta bloqueia a publicação.
- O preparo do pacote preserva integralmente os três convites existentes; a otimização automática aplica-se apenas aos novos.
- Arquivos soltos na raiz, pastas sem index, extensões duplicadas, links locais quebrados em convites novos e arquivos acima de 25 MiB bloqueiam a publicação.
- Referências dinâmicas JavaScript e serviços externos devem ser conferidos manualmente. Avisos de OG nos convites antigos não alteram o conteúdo já entregue.
- A publicação não inclui arquivos de automação, documentação ou testes. Nunca coloque senhas, tokens ou documentos pessoais na pasta dos convites.
- Preserve o endereço oficial do casamento: https://digital.kgconvites.com.br/casamentowesleyemaysa/
- O repositório antigo está arquivado. O backup anterior à faxina permanece em `backup/pre-faxina-2026-12-18`.

## Infraestrutura

Cloudflare Pages: projeto `convites-kg`, branch de produção `main`, domínio existente.
Não crie outro projeto nem altere DNS/domínio. A publicação automática de produção deve estar desativada. As prévias de branches continuam disponíveis se um trabalho técnico precisar delas, mas não são necessárias no fluxo cotidiano.
O token de publicação fica em GitHub Actions Secrets como `CLOUDFLARE_API_TOKEN` (somente Pages Write na conta KG). Nunca o coloque no código. Revogue tokens de manutenção quando não forem mais necessários.

Durante a migração, a automação também aceita temporariamente `CLOUDFLARE_CLEANUP_TOKEN` se o Secret padrão não existir. Substitua por um token dedicado Pages Write no Secret padrão e revogue o token amplo assim que possível.
