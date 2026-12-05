# Política de contribuições

O Ilê Axé Map recebe correções, complementos e pedidos de inclusão e de retirada vindos
das próprias casas. Esta política diz o que chega, o que é publicado, o que nunca é
publicado, por quanto tempo o resto é guardado e como se pede para sair.

Página espelhada no site: `politica-de-contribuicoes.html`; o formulário fica em `contribuir.html`.

## 1. Princípio

Quem decide o que aparece sobre uma casa é a casa. O mapa parte de dados públicos e de
fontes de terceiros; a ficha só se torna confiável quando a própria comunidade a confirma,
corrige ou completa. Por isso a contribuição não é um "comentário": é a via pela qual o
registro pode passar a ter autoridade própria.

## 2. O que pode ser pedido

| Pedido | O que acontece |
|---|---|
| **Completar** ficha existente | Campos públicos são preenchidos no registro |
| **Corrigir** informação errada | Campo apontado é substituído; o valor anterior fica registrado |
| **Incluir** casa que não está no mapa | Novo registro é criado, com coordenada a partir do endereço |
| **Retirar** registro | O registro sai do mapa em até 7 dias, **sem exigir justificativa** |

A retirada é um direito, não um pedido a ser avaliado. Não há negociação, não há
"verificar se é mesmo a casa" antes de tirar.

**O que a retirada alcança.** Ela remove o registro do mapa e dos arquivos de dados que o
alimentam nas versões seguintes. Ela **não** apaga o que já foi publicado: o repositório é
versionado, e versões anteriores permanecem no histórico do Git e nos depósitos de
preservação já publicados. Se o pedido for por risco à segurança da casa, a equipe reescreve
o histórico do repositório e publica uma versão corrigida do depósito: o DOI anterior
continua existindo como referência de citação, mas passa a apontar para a versão sem o
registro, e o arquivo antigo é removido do depósito quando a plataforma permite. A casa é
informada do que foi feito e do que não foi possível fazer.

A retirada é **reversível**: enquanto a casa quiser, o registro pode voltar. Para isso, uma
cópia interna do registro retirado fica guardada fora do repositório.

## 3. O que é publicado

Só o que descreve a casa:

- nome do terreiro, centro ou casa;
- tradição, nação, raiz/linhagem, linha, orixá regente;
- ano de fundação;
- município e UF — sempre;
- endereço, **somente quando a própria casa o envia e autoriza**: com número se ela marca
  "Sim", sem número se marca "Sim, mas não publiquem o número";
- redes sociais da casa, quando são o perfil institucional dela (perfil pessoal de terceiro
  não é publicado);
- foto da fachada, quando enviada pela casa — **o envio da imagem é a autorização** —, sem pessoas identificáveis.

A foto chega por e-mail, porque o formulário não aceita anexo. Quem envia a imagem está
autorizando a publicação: o projeto não pede uma segunda confirmação. Só não são publicadas
imagens com pessoas identificáveis, nem imagens que não mostrem a casa. Se a casa mudar de
ideia, a foto sai do mapa a pedido, como qualquer outro dado.

A marca depende de quem respondeu, e não do fato de ter havido contribuição:

- **"dados confirmados pela liderança da casa"** — só quando quem respondeu se declara
  liderança e representa a casa;
- **"dados atualizados por contribuição"** — quando quem respondeu é membro, familiar,
  pesquisador ou outra pessoa; a ficha diz isso e não atribui a confirmação à liderança;
- **"registro incluído pela própria casa"** — nas inclusões feitas por liderança;
- **"registro incluído a partir de contribuição de membro da comunidade"** — nas inclusões em
  que quem respondeu não é liderança.

Todas as marcas vêm com a data da contribuição.

## 4. O que nunca é publicado

- **nome civil** de quem respondeu;
- **nome da liderança responsável** (a casa é publicada; a pessoa não é obrigada a aparecer);
- e-mail, telefone, endereço residencial, CPF ou qualquer dado de contato;
- o **ponto de referência** ("em frente ao campo", "ao lado da escola"): serve para conferir
  a coordenada e nunca é publicado;
- o texto integral da mensagem enviada;
- qualquer informação marcada como "não publicada" no formulário.

Esses itens servem apenas para responder a quem enviou e para resolver dúvidas sobre o
registro.

## 5. Onde o dado pessoal fica guardado

O repositório do mapa é **público** — tudo que está nele é visível, inclusive o histórico.
Por isso:

- dados públicos da ficha ficam no repositório, em `data/contribuicoes/*.json`;
- **dados pessoais não entram no repositório em nenhuma hipótese**, nem em arquivo morto;
- eles ficam **fora da árvore do repositório**, numa pasta privada de uma máquina
  administrada pela equipe (`~/.hermes/cofre/ileaxe-privado/`); não existe pasta de dados
  pessoais dentro do clone, o que elimina o risco de um `git add -f` vazá-los;
- a mensagem original, se contiver dado pessoal, é apagada da caixa de e-mail depois do
  registro, ficando só a ficha anonimizada;
- quando o envio é feito pelo formulário do site, a submissão passa pelo **Formspree**, que
  atua como operador: recebe, filtra spam e encaminha por e-mail para a equipe. Ele guarda
  uma cópia por até 30 dias, prazo do plano gratuito;
- o e-mail de destino é uma caixa **Gmail** (`ileaxemap@gmail.com`), operada pela equipe; é lá
  que nome, contato e vínculo com a casa ficam até a ficha ser registrada;
- nada é usado para outro fim, e o formulário não cria perfil de quem responde.

## 6. Por quanto tempo

| Item | Prazo |
|---|---|
| Ficha pública (dados da casa) | indefinido, enquanto a casa quiser |
| Dado pessoal de quem contribuiu | até 12 meses após a publicação, ou imediatamente se pedido |
| Mensagem original no e-mail | apagada em até 30 dias após o registro |
| Registro de que houve contribuição (data, canal, tipo) | indefinido — é o que sustenta a marca de confiabilidade |

O registro de que *houve* uma contribuição não é dado pessoal: é a procedência da ficha.

## 7. Como pedir retirada de dado pessoal

Basta escrever para **ileaxemap@gmail.com** dizendo o que deve sair. Não é preciso
justificar. O prazo é de até 7 dias, e o pedido se aplica também a dados publicados antes
desta política existir. Vale o mesmo alcance descrito na Seção 2: o dado sai do mapa e dos
arquivos atuais; versões já publicadas no histórico do repositório e em depósitos de
preservação exigem o procedimento manual descrito ali, que a equipe executa quando o pedido
é por segurança.

## 8. Contribuições recebidas antes desta política

Mensagens que chegaram por e-mail, WhatsApp ou redes sociais antes da existência do
formulário são tratadas com as mesmas regras, com uma diferença: nem sempre há
autorização explícita registrada. Nesses casos:

- o que for de fonte pública (CNPJ, CEAO, cadastros) já está publicado e não depende disso;
- o que veio de mensagem pessoal só entra no mapa com autorização identificável;
- sem autorização localizável, o material fica registrado como *pendente de confirmação*
  e não é publicado.

## 9. Como enviar agora

O formulário fica em `contribuir.html` do site. Se preferir, a mesma estrutura está
disponível por e-mail em **ileaxemap@gmail.com** — mas o formulário evita os três
problemas mais comuns das mensagens recebidas: campo faltando, autorização ausente e
informação sem saber a qual registro se refere.
