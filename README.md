# KG Convites

Repositório central de convites digitais estáticos. Cada convite novo tem uma pasta própria, com um `index.html` e os seus arquivos de mídia.

## Organização

- `casamentowesleyemaysa/`: convite entregue. Não modificar arquivos, rotas ou mídias sem autorização expressa. Os arquivos existentes na raiz associados ao casamento também são preservados.
- `melissa1ano/`: convite de aniversário; entrada `index.html`. As mídias originais foram copiadas sem alterações. O HTML existente usa imagens embutidas e som gerado por código; música e imagem adicional ficam disponíveis para futura configuração.
- `save-the-date/`: Save the Date; entrada `index.html`.
- `_redirects`: compatibilidade com caminhos antigos.

## Publicação planejada

Cloudflare Pages, branch de produção `main`, sem framework nem compilação (comando vazio ou `exit 0`), saída na raiz. Antes de alterar a configuração existente, confirmar o projeto conectado, o domínio ativo e o endereço exato do casamento entregue.

## Segurança de entrega

Crie uma branch por alteração, confira cada referência de mídia e valide o convite no preview antes de integrar em `main`. Não apague projetos, branches de backup nem arquivos de convites já enviados. Não use a raiz para novos convites. A página `404.html` impede que endereços inexistentes exibam o convite da raiz. O endereço oficial do casamento, confirmado no `og:url` de seu HTML, é `https://digital.kgconvites.com.br/casamentowesleyemaysa/`. O arquivo da raiz continua preservado. Antes da publicação, valide ambas as rotas e os endereços antigos no ambiente de prévia.
