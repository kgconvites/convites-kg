# KG Convites · Manual de publicação

**Um repositório, um domínio e uma pasta por convite.**  
Repositório oficial: `kgconvites/convites-kg`.  
Domínio: `https://digital.kgconvites.com.br/`.

## Como criar um convite

1. Prepare uma pasta única, por exemplo `alice-5-anos` (minúsculas, sem espaços ou acentos).
2. Coloque dentro dela o arquivo `index.html` e todas as mídias usadas. Use caminhos relativos e nomes idênticos aos arquivos.
3. Para a prévia do WhatsApp, prefira um único arquivo `preview.jpg`, `preview.png`, `preview.webp` ou `preview.jpeg`, na pasta do convite ou em `imagens/`. O HTML deve ter as metatags de título, descrição e URL. Se usar prévia personalizada, mantenha o endereço correto em `og:image`.
4. Envie a pasta ao GitHub em uma branch separada. Não substitua a página `index.html` da raiz.
5. Abra o pull request e espere a validação automática. Corrija arquivos faltantes, nomes ou referências quebradas; a prévia do Pages permite testar antes de integrar.
6. Abra a prévia no celular: envelope, vídeo, música, localização, RSVP, presentes, compartilhamento e todas as telas. Os testes automáticos não substituem essa conferência.
7. Integre em `main` somente após aprovar. **A integração por si só não publica em produção.**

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
- `.github/workflows/`: validação e publicação manual.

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
Não crie outro projeto nem altere DNS/domínio. A publicação automática de produção deve estar desativada; mantenha prévias de branches para testes.
O token de publicação fica em GitHub Actions Secrets como `CLOUDFLARE_API_TOKEN` (somente Pages Write na conta KG). Nunca o coloque no código. Revogue tokens de manutenção quando não forem mais necessários.

Durante a migração, a automação também aceita temporariamente `CLOUDFLARE_CLEANUP_TOKEN` se o Secret padrão não existir. Substitua por um token dedicado Pages Write no Secret padrão e revogue o token amplo assim que possível.
