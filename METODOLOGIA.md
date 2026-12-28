# Nota técnico-metodológica

## Ilê Axé Map — Terreiros de Candomblé e espaços religiosos afro-brasileiros no Brasil

**Versão do conjunto de dados:** 2.1 (texto-base deste arquivo)<br>
**Versão publicada e atualizada:** 5.0 — ver <https://labhdufba.github.io/ile-axe-map/metodologia.html><br>
**Data de extração e integração:** 25 de julho de 2026; fontes adicionais incorporadas até 24 de novembro de 2026<br>
**Responsabilidade:** Leonardo Fernandes Nascimento — Laboratório de Humanidades Digitais da Universidade Federal da Bahia (LABHD/UFBA)<br>
**Repositório:** <https://github.com/LABHDUFBA/ile-axe-map><br>
**Mapa:** <https://labhdufba.github.io/ile-axe-map/>

> **Nota de versão.** Este arquivo conserva o texto-base da versão 2.1, de recorte baiano e quatro fontes. A versão publicada e efetivamente atualizada é `metodologia.html` (conjunto de dados v5, escopo nacional). Para que a proveniência não dependa de metadados dispersos, as fontes incorporadas nas versões 3 e 4 estão documentadas nas Seções 3.5 a 3.10, com suas datas de coleta e limites, e a lista de referências da Seção 13 foi ampliada para incluir todos os sites consultados.

> **Sétima leva de 17/12/2026.** A camada tem **8.264 registros**, com **5.712 visíveis por padrão**. Entraram duas
> mudanças: o Ilê de Iansã e Zé Pilintra (Florianópolis/SC; Umbanda, 2026), com endereço na Rua Waldemar Ouríques,
> Capoeiras, **sem o número do imóvel** a pedido da casa, e ponto do trecho da via no CNEFE 2022; e o Ilé Àiyé
> Ajagbòrò Igi Aşé Jagun (Franco da Rocha/SP), que já estava na camada e passa a ter o endereço que a casa declarou
> em 08/12 — Rua Alana Caldas, 04, Bairro dos Penhas, CEP 07801-000 —, no lugar do ponto do perfil do Google em via
> rural. O CNEFE registra essa via só com número 0 e não traz "Bairro dos Penhas" como localidade: o endereço foi
> publicado como a casa o escreveu, e a diferença de nome do bairro ficou como pendência de conferência.

> **Sexta leva de 17/12/2026.** A camada tem **8.263 registros**, com **5.711 visíveis por padrão**. Entrou o
> Muna Nzo Kongo dia Mayala Mavuemba Nkosi Biole (Rua Alice Freitas, 366 — Vaz Lobo, Rio de Janeiro/RJ;
> Candomblé, nação Congo Angola, raiz Paquetá Gomeia, regente Nkosi, 1966), enviado por membro da casa. O
> endereço chegou como “Alice de Freitas”, grafia que não aparece no CNEFE nem no OpenStreetMap: o logradouro
> no cadastro do IBGE é Rua Alice Freitas, CEP 21371-220, o mesmo CEP do número 366. A coordenada é de rua —
> mediana do bloco 340–399 no CNEFE 2022, a cerca de 25 m do pino do Google para o número.

> **Quinta leva de 08/12/2026.** A camada tem **8.263 registros**, com **5.710 visíveis por padrão**. Entraram o
> Centro de Umbanda Justiça, Amor e Caridade (São Paulo/SP; Umbanda, 1983), enviado por membro da casa e por
> isso rotulado “localização declarada em contribuição — em validação”, e o C.A.I.X.O. - Centro Africanista
> Ilê Xangô e Oxum (Porto Alegre/RS; Umbanda e Batuque, nação Cabinda-Jeje, 2015), sem o número do imóvel a
> pedido da casa. Duas fichas foram completadas: a Casa de Fé Triângulo do Amor (Nossa Senhora do Socorro/SE)
> passa de centróide municipal a ponto de mapa, com endereço e ficha (Umbanda Traçada e Candomblé ketu,
> regente Ọbalúaiyé, 1985), e o Terreiro Pena Vermelha (Botucatu/SP), que já existia como registro do CNPJ
> oculto por geocode não resolvido, recebe o ponto enviado pela casa. Entrou a foto da fachada do Terreiro do
> Caboclo Guarani de Oxóssi (Cachoeira/BA). Uma terceira casa, o Ilê Omiyalé Bomí Comunidade de Matriz
> Africana (Porto Alegre/RS; Umbanda e Batuque, nação Jeje Ijexá, 2002), teve a ficha recuperada do spam, e
> o Nzo Caxuté (Valença/BA) recebeu uma imagem enviada pela casa — captura do Google Maps, com a origem
> declarada no crédito e substituível por uma foto tirada pela própria casa.

> **Quarta leva de 06/12/2026.** A camada tem **8.260 registros**, com **5.705 visíveis por padrão**. Entraram o
> HUNKPAME SAVALU VODUN SOGBÒ (Santa Rita/PB; Candomblé e Jurema, nação Jêje Savalu, raiz Savalu, 2021) e o
> Ile Axé Omin Funké (Aparecida de Goiânia/GO; Candomblé ketu, raiz Bamboxê, 2017), os dois pelo formulário e
> declarados por liderança que se apresenta como representante da casa, com o ponto que cada casa indicou.
> A Casa Vozinha dos Pretos (São Paulo/SP) entrou pelo caminho inverso: mandou a foto da fachada pedindo a
> inclusão, sem ficha, e o registro foi montado a partir do perfil público da própria casa no Google — a
> precisão consta como declarada pela fonte, não como confirmada pela liderança. O registro que vinha do CNPJ
> como FAMILIA A R C (Campinas/SP) passa a se chamar Templo de Umbanda Sinhá Catarina Ilê Asé Obatala Orisanlá,
> por pedido de membro que declarou não representar a casa: a ficha diz "completada a partir de contribuição de
> membro" e a grafia antiga continua na busca. O Ilé Àiyé Ajagbòrò Igi Aşé Jagun (Franco da Rocha/SP; Candomblé, 2012) entrou pela foto do portão enviada pela casa, que se apresentou como "O Terreiro de Jagun": a ficha foi montada com o site, o perfil do local e o CNPJ da própria casa, sem endereço (não declarado ao projeto) e com o ponto do perfil do local, que o cadastro do CNPJ não confirma.

> **Terceira leva de 29/11/2026.** O **Ilê Obá Olufon Dein** (Pacajus/CE; Candomblé, nação Nagô, raiz Sítio de
> Pai Adão, 2023) entra com **8.243 registros** e **5.689 visíveis**. O nome foi corrigido pela casa por e-mail —
> o formulário trazia o nome civil de quem respondeu no campo do nome — e a coordenada vem do ponto de mapa que a
> própria casa enviou (Sítio Água Boa / Omi Odara Agrofloresta, Mangabeira). O endereço entrou na ficha — rua sem
> número, com autorização tratada como implícita no envio, por decisão editorial do projeto; o ponto de referência
> permanece fora, pela regra de nunca publicá-lo.

> **Publicação de 29/11/2026, segunda leva.** A camada tem **8.242 registros**, com **5.688 visíveis por padrão**.
> Entraram o Centro de Umbanda Nossa Senhora de Aparecida (Tapiramutá/BA, contribuição de membro, coordenada de
> número exato no CNEFE) e o Ilê Funfun Asé Iya Omi (São Paulo/SP, membro, precisão de CEP, oculto o número).
> A Tenda de Umbanda Caboclo Sete Flechas (Uberaba/MG) passou a visível com coordenada de face de quadra,
> declarada pelo endereço — as duas contribuições de membro aparecem com "declarada em contribuição — em validação",
> nunca como confirmadas pela liderança.

> **Atualização de 29/11/2026.** A camada tem agora **8.240 registros**, dos quais **5.685 visíveis por padrão**.
> A leva acrescentou duas casas novas (ILÈ ÀSE TOBI OBATALÁ, Ituiutaba/MG, com endereço exato no CNEFE; Tenda de
> Umbanda Caboclo Sete Flechas, Uberaba/MG, em nível de rua) e completou o Tòlorí Jàgún (Simões Filho/BA) com
> orixá regente e foto de fachada autorizada pela casa. **2.087 dos 8.240 registros (25,3%) seguem sem município**
> e 345 sem UF, pelos mesmos motivos de fonte já registrados.

> **Atualização de 27/11/2026.** A camada publicada tem **8.238 registros**, dos quais **5.684 visíveis por padrão**. O total inclui as contribuições das casas aplicadas até esta data (a última rodada trouxe 14 inclusões e 1 correção; a segunda leva do mesmo dia, mais 5 inclusões e 1 correção de nome) e a fusão de dois registros CEAP da mesma casa. Este arquivo mantém o texto-base 2.1 e não substitui a metodologia vigente.

> **Regras de publicação e limites do dado (29/11/2026).** Uma regra única vale para as três páginas públicas (mapa, guia de colaboração e política de contribuições): **município e UF aparecem sempre; endereço só quando a própria casa o envia e autoriza**, com número se ela autoriza, sem número se pede para ocultá-lo; **ponto de referência nunca é publicado** (fica para conferência interna); redes sociais só quando são o perfil institucional da casa; foto só com autorização e sem pessoas identificáveis. A marca "dados confirmados pela liderança da casa" só é aplicada quando quem respondeu se declara liderança e representante; contribuição de membro, familiar ou terceiro recebe "dados atualizados por contribuição". Registros ocultos por padrão **não são registros não publicados**: eles continuam no arquivo público `data/v5/terreiros_nacional_v5.geojson`, que é baixável — oculto é o desenho no mapa, não o dado. Limite da base: **2.085 dos 8.264 registros (25,2%) não têm município** e 345 não têm UF, por ausência na fonte, não por erro do site. A deduplicação da v5 está descrita na Seção 4.4 da nota vigente.

> **Nota de leitura.** O Ilê Axé Map não constitui um censo, um cadastro oficial nem um inventário exaustivo das comunidades religiosas afro-brasileiras no Brasil. Trata-se de uma infraestrutura cartográfica de pesquisa que integra registros oriundos de fontes públicas heterogêneas. Cada ponto representa um **registro consolidado**, com diferentes graus de completude e validação — não a certificação definitiva da existência, da identidade religiosa ou da situação atual de uma comunidade.

---

## 1. Finalidade e escopo

O **Ilê Axé Map** é um atlas digital de acesso público dedicado à reunião, à organização e à visualização de informações públicas sobre terreiros de candomblé e outros espaços religiosos afro-brasileiros relacionados à Bahia. O projeto procura reduzir a dispersão informacional entre bases institucionais, plataformas cartográficas e cadastros de natureza distinta, oferecendo uma camada integrada para consulta, pesquisa e documentação.

A proposta combina três objetivos:

1. **documental**, ao aproximar registros que se encontram fragmentados em diferentes fontes;
2. **analítico**, ao permitir a observação exploratória de distribuições territoriais, lacunas de cobertura e diferenças entre bases;
3. **infraestrutural**, ao disponibilizar dados e código em formatos inspecionáveis, passíveis de crítica, correção e atualização.

O universo empírico é formado por ocorrências recuperadas em quatro fontes: OpenStreetMap, Google Places, Centro de Estudos Afro-Orientais da Universidade Federal da Bahia (CEAO/UFBA) e levantamento da Secretaria Municipal da Reparação de Salvador, distribuído pela SEFAZ/Salvador. Essas fontes não foram produzidas com a mesma finalidade, no mesmo período ou segundo os mesmos critérios. Sua integração, portanto, não elimina as diferenças de origem: torna-as metodologicamente visíveis.

A unidade básica do projeto é o **registro de fonte**. Após normalização, comparação e deduplicação, um ou mais registros podem ser reunidos em uma única entrada consolidada. Essa operação é técnica e probabilística: comunidades distintas podem apresentar nomes semelhantes, enquanto a mesma comunidade pode aparecer com grafias, endereços ou coordenadas diferentes.

---

## 2. Síntese quantitativa da versão 2.1

Os números abaixo foram apurados a partir dos artefatos efetivamente preservados no repositório e da contagem dos registros contidos nos arquivos — e não apenas dos metadados declarativos de versões anteriores.

### 2.1. Composição por fonte

| Fonte | Registros materializados antes da consolidação entre fontes | Registros na base consolidada v2.1 | Registros com coordenadas na camada cartográfica |
|---|---:|---:|---:|
| OpenStreetMap | 44 | 20 | 20 |
| Google Places | 1.408 | 550 | 550 |
| CEAO/UFBA | 1.155 | 1.155 | 1.155 |
| SEMUR — SEFAZ/Salvador | 635 | 234 | 0 |
| **Total** | **3.242** | **1.959** | **1.725** |

A coluna inicial descreve as ocorrências persistidas nos artefatos que antecederam a consolidação entre fontes. Ela não deve ser confundida com o número transitório de respostas produzidas pelas APIs durante a coleta. A coluna intermediária registra a fonte principal do registro sobrevivente após a deduplicação; ela não preserva, na versão atual, toda a cadeia de sobreposições entre fontes.

Os totais de **1.959 registros consolidados** e **1.725 feições publicadas** foram recalculados diretamente dos arrays presentes no commit auditado. Os blocos de metadados internos de `data/terreiros_all_sources_v2.json` e `data/terreiros_v2.geojson` ainda conservam contagens de etapas anteriores e não devem ser utilizados como retrato da versão corrente.

### 2.2. Fluxo de processamento

```text
3.242 ocorrências materializadas nas quatro fontes
        │
        ├── normalização e deduplicação entre fontes
        ▼
2.158 registros consolidados
        │
        ├── CEAO/UFBA torna-se fonte primária (1.155 registros completos)
        ├── remoção heurística de 499 falsos positivos prováveis (Google/OSM)
        ├── remoção de 30 registros externos ao recorte operacional
        ▼
1.959 registros na base consolidada v2.1
        │
        ├── 1.725 registros com coordenadas no recorte operacional da Bahia
        └──   234 registros SEMUR sem coordenadas extraídas
```

O total de **1.959 registros** não equivale a 1.959 terreiros presencialmente verificados. Ele expressa o resultado atual de um pipeline de integração, deduplicação e filtragem. Os **1.725 pontos cartográficos** correspondem ao subconjunto com coordenadas que permaneceu após a aplicação do recorte territorial operacional.

---

## 3. Fontes e procedimentos de aquisição

### 3.1. OpenStreetMap

O OpenStreetMap (OSM) é uma base geográfica colaborativa e aberta. A coleta foi realizada por meio da **Overpass API**, com uma consulta composta por diferentes combinações de atributos e expressões nominais relacionadas ao universo de interesse. Entre os critérios empregados estão:

- `amenity=place_of_worship` associado a `religion=candomblé`;
- `amenity=place_of_worship` associado a `religion=afro_brazilian`;
- `denomination=candomblé`;
- nomes contendo expressões como *terreiro*, *candomblé*, *ilê axé*, *ilê asé* e *centro de umbanda*.

O coletor versionado consulta apenas objetos do tipo **nó** (`node`). Caminhos (`way`) e relações (`relation`) não integram essa rotina. O script converte os resultados para GeoJSON e preserva, quando disponíveis, identificador OSM, nome, categoria, denominação, endereço, telefone, sítio eletrônico e demais etiquetas de origem.

A camada pré-consolidação arquivada contém **44 registros OSM**; após a comparação com as demais fontes e a etapa de filtragem, **20 registros** permanecem na versão 1.3. Como o OpenStreetMap é continuamente editado, a repetição da consulta em outra data pode produzir resultados diferentes.

### 3.2. Google Places

A coleta no Google Places foi estruturada como uma busca textual multipassagem, combinando expressões relacionadas a terreiros e religiões afro-brasileiras com referências territoriais a municípios e localidades baianas. Entre as expressões registradas nos dados recuperados estão *terreiro de candomblé*, *candomblé*, *ilê*, *ilê asé*, *abassá*, *inzo*, *casa de santo*, *centro de candomblé* e *centro religioso afro-brasileiro*.

A camada persistida antes da consolidação contém **1.408 identificadores `place_id` distintos**. Os registros incluem, quando retornados pelo serviço, nome, endereço, coordenadas, categorias da plataforma, avaliação, número de avaliações, situação operacional, localidade e expressão de busca associada.

Após a deduplicação entre fontes, a filtragem de falsos positivos prováveis e a remoção de ocorrências externas ao recorte operacional, **693 registros atribuídos ao Google Places** permanecem na base consolidada.

A interface de busca do Google Places favorece entidades com presença digital e tende a incorporar estabelecimentos que apenas compartilham palavras frequentes com o vocabulário religioso — por exemplo, “casa”, “axé”, “santo” ou nomes de municípios. Por essa razão, os resultados dessa fonte foram submetidos a uma etapa específica de controle semântico, descrita na Seção 5.

O repositório preserva os resultados incorporados, mas não contém, na versão auditada, o script completo de coleta, os logs de paginação nem o histórico integral das requisições. A reprodução exata dessa etapa é, portanto, limitada.

### 3.3. CEAO/UFBA

A base pública **Mapeamento dos Terreiros de Salvador**, vinculada ao Centro de Estudos Afro-Orientais da UFBA, constitui a fonte de maior densidade histórico-descritiva do projeto. Seu universo declarado é a cidade de Salvador. As páginas preservadas utilizam uma estimativa populacional de 2005 e organizam os mapas históricos até o intervalo 2001–2006; esses marcadores situam temporalmente o levantamento, mas não permitem atribuir a todos os registros uma única data de observação. A extração digital para o Ilê Axé Map ocorreu em 2026 e não deve ser confundida com a produção original das informações.

Foram materializados **1.155 registros**, acompanhados, em diferentes níveis de completude, por campos como:

- nome da comunidade;
- liderança religiosa;
- nação ou tradição declarada;
- orixá ou entidade regente;
- ano de fundação;
- endereço, bairro e CEP;
- telefone;
- coordenadas geográficas;
- imagens em miniatura e em maior resolução.

No arquivo estruturado, **1.135 registros possuem referências preenchidas nos campos `foto_thumb` e `foto_grande`**, enquanto o repositório conserva **1.081 miniaturas fotográficas** obtidas durante a coleta. Referência remota e arquivo efetivamente preservado são, portanto, métricas distintas. Após a consolidação com as demais bases, **682 registros com atribuição principal ao CEAO/UFBA** permanecem na versão 1.3.

A redução entre os 1.155 registros de origem e os 682 registros atribuídos ao CEAO na base final não significa, por si só, exclusão de 473 comunidades. Parte dessas ocorrências foi agregada a registros considerados equivalentes durante a deduplicação, e a contagem final por fonte corresponde apenas à procedência principal preservada no registro sobrevivente.

### 3.4. SEMUR — SEFAZ/Salvador

A quarta fonte é um mapa cartográfico da **Secretaria Municipal da Reparação de Salvador (SEMUR)**, publicado em 2020 e distribuído pela infraestrutura geográfica da SEFAZ/Salvador. A lista nominal foi extraída por reconhecimento óptico de caracteres e revisão estrutural, resultando em **635 pares de código e nome**.

O documento original apresenta informação cartográfica em sistema UTM, fuso 24S, referida ao SIRGAS 2000. Essas coordenadas não foram extraídas para a versão atual. Em consequência, os registros SEMUR participam da base consolidada e do processo de deduplicação nominal, mas não aparecem como pontos no mapa interativo. Após a comparação com as demais fontes, **234 registros SEMUR sem coordenadas** permanecem na base v2.1.

A diferença entre contagens apresentadas em documentos derivados e a lista OCR deve ser tratada como questão de proveniência, não resolvida por simples inferência. A versão atual adota como referência operacional os 635 registros efetivamente estruturados no arquivo de origem preservado no repositório.

### 3.5. CNPJ/Receita Federal

Os registros cadastrais do **CNPJ** (Receita Federal do Brasil, dados abertos: <https://dados.gov.br/dados/conjuntos-dados/cadastro-nacional-da-pessoa-juridica---cnpj>) foram triados por natureza societária associada a terreiros e comunidades afro-brasileiras — razão social ou nome fantasia contendo expressões como *terreiro*, *ilê axé*, *umbanda*, *candomblé*, *quimbanda*, *tenda*, *nzo*, *abassá* —, com exigência de situação cadastral ativa. A localização foi obtida por geocodificação dos endereços declarados (Nominatim e, nas versões seguintes, Places API com critérios conservadores), com registro explícito da classe de precisão. Apenas retornos de alta precisão integram a camada publicada; centróides de CEP, de rua ou de pontos vizinhos permanecem em validação. O arquivo público não expõe CNPJ, endereço completo, CEP, telefone ou e-mail. A fonte introduz viés específico: comunidades formalizadas juridicamente têm mais chance de aparecer, e o endereço fiscal pode divergir do local de culto.

### 3.6. Mapeando Axé

Levantamento colaborativo de alcance nacional (<https://www.mapeandoaxe.org.br/>), maior volume de ocorrências do conjunto. Aporta nome, localização e, em parte dos casos, tradição e nação declaradas; na v4.8, o campo de nação e linha dessa fonte foi recomposto a partir do registro original, sem inferência. Como base de contribuição voluntária, está sujeita a variação de critério e atualidade entre contribuidores.

### 3.7. CEAP — Mapa do Axé

Mapa colaborativo nacional mantido pelo CEAP — Centro de Apoio às Populações Afro-descendentes (<https://mapadoaxe.ceapoficial.org.br/>). A contribuição de **286 ocorrências** foi incorporada com proveniência preservada, proveniente de cadastro autodeclarado em plataforma aberta.

### 3.8. AxéCloud — avaliado e não incorporado

O **AxéCloud** (<https://axecloud.com.br/terreiros>) mantém diretório com cerca de 14 mil perfis públicos. A avaliação de proveniência de novembro de 2026 concluiu que se trata de **diretório comercial derivado de plataforma**, não de cadastro comunitário: coordenadas majoritariamente oriundas de `google_maps_url`, fotos em diretório de conteúdo coletado e totalidade da amostra auditada com `verificada: false`. Foi **deliberadamente não incorporado**: aumentaria o volume sem acrescentar evidência independente.

### 3.9. Atlas do Axé — Amazonas (na base desde a v5)

O **Atlas do Axé** (<https://atlasdoaxe.lovable.app/>) reúne **177 registros em 10 municípios do Amazonas**, 152 deles em Manaus. Coleta em 24 de novembro de 2026 a partir da função pública que serve os dados da aplicação, com decodificação do formato de serialização e script versionado (`scripts/ingest_atlas_axe.py`). Composição: 174 terreiros ou templos, 2 lojas de artigos religiosos (a confirmar) e 1 associação. Por decisão editorial, **estabelecimentos comerciais não integram o mapa**: as duas lojas foram excluídas da camada normalizada, restando **175 registros, 171 com coordenada**; a associação foi mantida. Limites: 100% dos registros com `situacao = "A verificar"`, precisão de coordenada majoritariamente "ponto do Google Maps" e ausência de licença declarada. Na auditoria contra a v4.8, **173 dos 175 registros são novos**.

### 3.10. AXÉS — LHS/UnB, Distrito Federal (na base desde a v5)

A plataforma **AXÉS**, do Laboratório de Habilidades Sociais da UnB (<https://lhs.unb.br/axes-social>), mantém cadastro **autodeclarado** de comunidades. Em 24 de novembro de 2026 o conjunto público continha **8 comunidades no Distrito Federal**, com fichas densas: ano de fundação, nação e linhagem, história de fundação (8 de 8), projetos sociais (6 de 8) e número declarado de membros. O payload não traz coordenadas; a localização foi obtida por geocodificação (Nominatim) com registro do nível de precisão — 1 em nível de endereço, 6 em centroide de região administrativa e 1 sem coordenada —, de modo que esses pontos **não devem ser publicados como localização exata**. Telefones, e-mails, endereços completos e nomes de dirigentes, embora publicados pela fonte, não são migrados. Um registro é a própria plataforma e é classificado como `projeto/plataforma`.

> **Estatuto das incorporações 3.9 e 3.10.** As duas fontes estão na camada publicada desde a **v5** (25/11/2026), construída por `scripts/build_v5.py` e auditada em `data/v5/auditoria_v5.json`. Na publicação de 25/11/2026, a v5 reunia **8.215 registros**: 8.036 da v4.8 + **172 do Amazonas** + **7 do Distrito Federal**. Com as contribuições das casas recebidas em 27/11, a camada atual tem **8.238 registros** (ver nota de 27/11). O Atlas entrou com 177 registros menos duas lojas de artigos religiosos (comércio não integra o mapa) e menos uma duplicata interna fundida; o AXÉS entrou com 8 comunidades menos o registro da própria plataforma. Das 179 entidades novas, 159 aparecem por padrão e 20 ficam ocultas até revisão (9 aproximações declaradas pela fonte, 4 centróides municipais e as 7 do Distrito Federal em centróide de região administrativa). A v4.8 permanece preservada, o que torna a operação reversível.

### 3.11. Terreiros do Brasil — coletada e não incorporada

O **Terreiros do Brasil** (<https://www.terreirosdobrasil.com.br/>) é uma plataforma colaborativa de cadastro de casas. Em agosto de 2026 o projeto coletou **260 registros**, dos quais **259 trazem coordenada** e **138 trazem endereço textual**; os arquivos estão preservados em `data/terreirosdobrasil/`, com resíduos da marcação HTML da origem nos endereços. A fonte foi considerada na primeira rotina de unificação, mas **não integra nenhuma camada publicada**: não está na v2, nem na v3, nem nas versões 4 e 5.

A ausência fica registrada por razão de método: uma lista de fontes que só mostra o que entrou sugere que tudo o que foi consultado foi incorporado — e não foi. Os 260 registros continuam no repositório e podem ser reavaliados.

---

## 4. Normalização, integração e deduplicação

### 4.1. Padronização mínima

As quatro fontes utilizam esquemas distintos. O pipeline converte os registros para uma estrutura comum, preservando tanto quanto possível os campos originais. Entre as operações de normalização estão:

- uniformização dos campos de nome e fonte;
- conversão das coordenadas para longitude e latitude em WGS 84 quando já disponíveis em formato compatível;
- tratamento de caixa, acentuação e espaços para fins de comparação nominal;
- manutenção de atributos específicos de cada provedor, como `place_id`, identificadores OSM, identificadores CEAO e códigos SEMUR;
- geração de uma camada GeoJSON destinada à interface cartográfica e de um JSON consolidado que também comporta registros sem coordenadas.

A normalização utilizada para comparação não deve substituir a grafia pública ou histórica dos nomes. A diversidade ortográfica — *Ilê/Ilé/Ylê*, *Axé/Asé/Axê*, *Ketu/Keto*, entre outras variações — pode expressar tradições, escolhas institucionais e histórias próprias. Sempre que possível, o valor exibido deve permanecer fiel à fonte considerada principal.

### 4.2. Critérios de correspondência

A deduplicação combina proximidade geográfica e semelhança nominal. Segundo a documentação metodológica do pipeline, dois registros podem ser tratados como candidatos à mesma entidade quando ocorre pelo menos uma das seguintes condições:

1. distância inferior a 50 metros entre as coordenadas disponíveis;
2. igualdade dos nomes após normalização;
3. inclusão substancial de uma forma nominal na outra, desde que a sequência comparada tenha mais de cinco caracteres.

Quando há correspondência, procura-se conservar o registro com maior densidade informacional e incorporar campos complementares da outra ocorrência. Esse procedimento reduziu **3.242 ocorrências de fonte a 1.959 registros consolidados** na versão 2.1, isto é, reuniu ocorrências consideradas redundantes.

A equivalência produzida por esse método é uma hipótese operacional. A proximidade espacial não garante identidade institucional, sobretudo em territórios com forte concentração de comunidades religiosas; nomes semelhantes também podem designar casas distintas, linhagens relacionadas ou mudanças históricas de denominação. Inversamente, mudanças de endereço, abreviações e diferenças ortográficas podem impedir a reunião de registros que se referem à mesma comunidade.

### 4.3. Proveniência após a fusão

Na versão 1.3, o campo `fonte` indica a procedência principal do registro sobrevivente. Na versão 2.1, o campo `fonte` foi refinado para refletir a CEAO/UFBA como fonte primária (1.155 registros completos), com Google, OSM e SEFAZ como complementares. Ele não funciona como uma relação exaustiva de todas as fontes que contribuíram para aquela entrada. Consequentemente, as contagens por fonte descrevem a **atribuição final de proveniência**, e não o grau real de sobreposição entre as bases.

Uma modelagem futura deverá preservar a relação muitos-para-muitos entre entidades consolidadas e registros de origem, com identificadores, datas de acesso, decisões de correspondência e histórico de alterações. Essa mudança permitiria auditar cada fusão sem depender apenas do registro final.

---

## 5. Controle de qualidade e falsos positivos

### 5.1. Por que filtrar

Buscas textuais em plataformas de lugares recuperam entidades que compartilham palavras com o campo religioso, mas não correspondem ao escopo do projeto. Hotéis, restaurantes, lojas, equipamentos públicos, igrejas cristãs, centros kardecistas, monumentos, acidentes geográficos e nomes de municípios podem aparecer porque contêm expressões como “casa”, “santo”, “axé”, “centro”, “terreiro” ou referências territoriais empregadas na consulta.

O controle de falsos positivos foi aplicado apenas aos registros atribuídos ao **Google Places** e ao **OpenStreetMap**. As entradas CEAO e SEMUR, provenientes de levantamentos institucionalmente orientados ao tema, não passaram pelo mesmo filtro nominal automatizado. Essa diferença de tratamento não equivale a uma auditoria independente da qualidade ou da atualidade desses registros.

### 5.2. Procedimento aplicado

A limpeza ocorreu em duas camadas:

1. **varredura inicial de nomes**, que classificou os registros Google consolidados em candidatos religiosos, casos ambíguos e falsos positivos prováveis;
2. **aplicação de listas de inclusão e exclusão**, com correspondência por substring, sem diferenciação entre maiúsculas e minúsculas.

A primeira varredura identificou **323 falsos positivos prováveis**. A segunda camada removeu outros **176 registros** por regras nominais adicionais, totalizando **499 exclusões**: 498 registros Google e um registro OSM. A lista integral das exclusões, acompanhada da regra acionada, está disponível em `data/falsos_positivos_removidos.json`.

Antes da exclusão, o algoritmo consulta uma lista de termos protetivos associados a possíveis terreiros — como referências a orixás, inquices, voduns, nações, “casa de santo”, “terreiro”, “ilê”, “axé”, “abassá”, “inzo”, “tenda” e expressões correlatas. Apenas na ausência desses sinais são aplicadas as regras de exclusão.

### 5.3. Estatuto da validação

A filtragem reduz ruído evidente, mas não constitui validação etnográfica, verificação presencial ou classificação supervisionada por especialistas. A versão atual não dispõe de:

- amostra-ouro rotulada de forma independente;
- dupla codificação humana;
- medida de concordância entre avaliadores;
- estimativas de precisão, revocação ou taxa residual de falsos positivos;
- validação presencial das entidades mantidas;
- revisão comunitária sistemática.

Por essa razão, as exclusões devem ser entendidas como **decisões heurísticas auditáveis**, e os registros remanescentes como candidatos com graus variados de confiança. As listas de termos podem produzir tanto falsos positivos quanto falsos negativos, especialmente diante da polissemia religiosa, das variações linguísticas e da diversidade de formas de autodenominação.

---

## 6. Georreferenciamento e controle territorial

### 6.1. Origem das coordenadas

As coordenadas publicadas foram herdadas das fontes OSM, Google Places e CEAO/UFBA. Não houve, na versão 2.1, geocodificação dos 234 registros SEMUR remanescentes. A camada cartográfica contém, portanto, **1.725 feições pontuais**.

O projeto não atribui a todas as coordenadas o mesmo grau de precisão. Dependendo da fonte, um ponto pode representar a entrada do imóvel, o centro de uma edificação, uma posição fornecida por plataforma colaborativa ou uma localização aproximada. A presença de coordenadas não deve ser interpretada automaticamente como confirmação da posição exata da comunidade.

### 6.2. Recorte operacional da Bahia

Para a checagem inicial foi utilizado um retângulo geográfico aproximado com os seguintes limites:

```text
longitude: -46,7 a -37,3
latitude:  -18,4 a  -8,5
```

Esse *bounding box* funciona como teste de plausibilidade e enquadramento visual; ele não substitui o polígono administrativo oficial do estado. Na camada v2.1, **1.725 pontos** estão dentro do retângulo operacional e possuem o marcador `geo_status: in_bahia`. Os **234 registros SEMUR** permanecem sem coordenadas.

Uma etapa anterior continha 30 pontos do Google Places fora desse recorte. Eles foram removidos da base consolidada e da camada publicada no commit `5b6b5bb`, permanecendo recuperáveis no histórico do repositório para fins de auditoria. Na versão corrente, não há feições externas ao recorte operacional.

### 6.3. Interpretação espacial

A distribuição de pontos expressa simultaneamente a geografia das comunidades e a geografia das fontes. Concentrações urbanas podem resultar de maior presença digital, cobertura institucional mais intensa, facilidade de georreferenciamento ou campanhas localizadas de mapeamento. Áreas com poucos registros não devem ser interpretadas como áreas com poucos terreiros sem evidência adicional.

O mapa é adequado para exploração, localização de registros e formulação de hipóteses. Não é, isoladamente, uma base amostral válida para estimar prevalência, densidade, crescimento ou ausência territorial.

---

### 6.4. Correção de novembro de 2026: colapso de coordenadas na fonte CNPJ

Setecentos registros da fonte CNPJ estavam gravados numa única coordenada — -5,1756 / -37,3358, o
centro de Mossoró (RN) — e marcados como `geocode_cnpj_v46_validado`, estado que a interface exibe
por padrão. O efeito visível era um bloco de setecentos marcadores empilhados num ponto, sem nome.

**Causa.** A onda de regeocodificação v46 (`scripts/regeocode_cnpj_v46.py`) usava o `entity_id` como
chave de junção. Para os registros cujo nome estava vazio, o identificador — gerado a partir do nome —
colide: são onze `entity_id` para setecentos registros. Uma única resposta do geocodificador foi
escrita setecentas vezes e o status foi promovido de aproximado para validado.

**Correção aplicada.** Os setecentos registros voltaram ao estado anterior à v46 (coordenada,
município, UF e `geo_status`), tomado da camada v4_5 e pareado por ordem dentro de cada `entity_id`:
664 voltaram a `centroide_suspeito` e 36 a `uf_divergente`, todos ocultos por padrão. Cada registro
reparado carrega `reparo: colapso_mossoro_v46`; a operação está em `data/v5/auditoria_v5.json` e é
reproduzida por `scripts/build_v5.py` a cada execução — o GeoJSON não foi editado à mão.

**Efeito nos totais.** A camada tinha, então, 8.215 registros; os visíveis por padrão passaram de 6.370
para 5.670. Nenhum outro registro foi alterado: ordem e coordenadas dos 7.515 restantes foram
comparadas antes e depois.

**O que a correção não resolve.** A identidade individual dos setecentos segue perdida — todos
compartilham o mesmo `entity_id` e o vínculo com a linha correspondente no bruto de CNPJ não pode ser
refeito sem reamarrar a chave na ingestão. O reparo devolve cada registro a uma localização aproximada
do estado correto, não à casa correta. O mesmo defeito aparece em menor escala fora do bloco: 178
identificadores repetidos somam 468 registros excedentes, e outros 163 registros não têm identificador
nenhum. Ambos permanecem no mapa e estão listados para auditoria.

### 6.5. Correção de dezembro de 2026: município e UF decididos pela malha do IBGE

A base herdada do v2 usa o campo `municipio` para coisas diferentes: às vezes o município, às vezes o
**bairro** (Liberdade, Paripe, Plataforma, em Salvador). Na camada v5 havia 2.040 registros visíveis
com município vazio ou com nome que não é município da UF declarada, e outros 102 sem UF.

**Procedimento.** Para cada registro visível com município vazio ou inválido, `municipio` e `uf` passam
a ser os do polígono municipal do IBGE (malha 2022, qualidade intermediária) que contém a coordenada —
ponto-em-polígono executado localmente, sem enviar nada a serviço externo. A lista de nomes e siglas
vem das localidades do IBGE. A conferência externa foi feita depois, por amostra: 40 feições
comparadas ao Geocoding reverso do Google, 40 concordantes (28/12/2026). O Google serviu apenas de
conferência — nenhuma coordenada, nome ou endereço do Google foi gravado na camada.

**Bairro não fica no arquivo.** Quando o valor anterior era bairro, ele sai da camada e vai para
`~/.hermes/cofre/ileaxe-privado/bairros_v2_2026-12-28.json`, fora do repositório: o mapa publica
município e UF, e bairro é localização fina. O campo `municipio_anterior`, que guardava bairro em
alguns registros, foi removido da camada (751 registros tinham a chave, 4 com valor).

**Registros ocultos.** Em feição oculta a coordenada é centroide, não ponto da casa: não serve para
decidir município. Nesses casos o bairro sai do campo e o município fica vazio — melhor sem dado do
que com dado errado. Registros ocultos cujo `municipio` é nome de município de outra UF (por exemplo
`Belém` declarado em `PI`) não são bairro, são divergência de UF: seguem ocultos e a UF é tratada na
§6.6.

**Resultado.** Município vazio entre os visíveis: 818 → 1 — a que restou é resolvida na §6.6. Sem UF: 102 → 0. Município inválido para a UF: 1.222 → 0. A operação é reproduzida por
`scripts/corrigir_municipio_malha.py` (`--seco` por padrão, `--aplicar` grava) e o registro fica em
`data/v5/auditoria_v5.json`, bloco `municipio`, sem nomes de bairro.

### 6.6. Correção de dezembro de 2026: UF impossível e o último visível sem município

Depois da §6.5 restaram 712 registros com par município/UF impossível — município que não existe na
UF declarada: `Belém` em `PI` (692), `Benevides` em `AC` (11), `Ananindeua` em `PI` e em `AC` (6),
`Recife` em `RJ`, `Camaragibe` em `RN`, `Igarassu` em `RS`. Todos são feições ocultas vindas do
Mapeando Axé, e a UF certa está na própria fonte: Belém, Benevides e Ananindeua ficam no Pará; Recife,
Camaragibe e Igarassu, em Pernambuco. A UF é decidida nesta ordem: UF declarada pela fonte, se o
município existe nela; UF única possível; polígono do IBGE sobre a coordenada. **Nenhuma coordenada foi
alterada** — a correção é de rótulo, e o `entity_id` herdado mantém o sufixo antigo. Reproduzido por
`scripts/corrigir_uf_impossivel.py` (`--seco` por padrão, `--aplicar` grava); antes/depois/motivo ficam
em `data/v5/auditoria_v5.json`, bloco `uf_impossivel`.

O último visível sem município era `IAX-007979`: a coordenada do way do OSM (1321467699) cai dentro da
Baía de Guanabara, a 68 m do polígono municipal mais próximo. Município e UF vieram do polígono mais
próximo da malha do IBGE — Rio de Janeiro, RJ —, e a coordenada ficou como está.

**Resultado.** Visíveis 5.726, nenhum sem município, nenhum sem UF, nenhum par impossível. O número de
838 ocultos com UF divergente, medido na §6.5 por nome de município, estava inflado por homônimos
(municípios que existem em mais de uma UF, como Alvorada e Bom Jesus): o total exato de pares
impossíveis é 712.

## 7. Categorias de navegação

A interface produz uma categoria derivada para permitir filtros e diferenciação visual. Essa classificação é calculada no navegador e não substitui os campos originais das fontes.

Quando o registro possui o campo `nacao`, a interface procura expressões associadas a Ketu/Nagô, Angola, Jeje, Umbanda, Candomblé e matriz africana. Na ausência desse campo, o classificador examina conjuntamente nome, religião, denominação e tipo de equipamento. Registros sem correspondência lexical são reunidos em **“Outro”**.

Essas categorias têm função exclusivamente instrumental. Elas não devem ser tomadas como taxonomia antropológica exaustiva, identidade religiosa certificada ou classificação autorizada pelas comunidades. Grafias não previstas pelo vocabulário podem ser encaminhadas para “Outro”, e casas com pertencimentos múltiplos podem ser reduzidas a uma única categoria em razão da ordem das regras. A análise substantiva deve recorrer aos campos de origem e, quando possível, à autodeclaração da comunidade.

---

## 8. Ética, segurança e governança dos dados

Terreiros e comunidades religiosas afro-brasileiras são historicamente expostos a racismo religioso, violência, invasões, estigmatização e destruição patrimonial. Essa condição altera o estatuto ético da cartografia. O fato de um dado estar publicamente acessível em sua fonte original não torna sua agregação automaticamente isenta de risco: uma interface unificada reduz o custo de localização, cruzamento e reutilização das informações.

A versão atual reúne nomes, coordenadas e, em parte dos registros, endereços, lideranças, telefones e imagens provenientes de fontes públicas. A publicação desses elementos deve observar os princípios de finalidade, necessidade, proporcionalidade, segurança e respeito à autodeterminação informacional. A inclusão no mapa não deve ser interpretada como consentimento individual ou comunitário ao projeto, nem como autorização para abordagem, visita, vigilância ou exploração comercial.

A governança responsável do atlas deve compreender:

1. **canal de correção e retirada**, por meio do qual comunidades possam solicitar atualização, ocultação ou remoção de informações;
2. **revisão de granularidade**, avaliando quando coordenadas exatas devem ser substituídas por localização aproximada ou agregação territorial;
3. **minimização de dados pessoais**, especialmente para nomes de lideranças, telefones e endereços residenciais;
4. **registro das decisões**, incluindo motivo, data e responsável por alterações sensíveis;
5. **consulta comunitária**, incorporando representantes das tradições mapeadas à definição das regras de publicação;
6. **avaliação periódica de risco**, considerando que mudanças no contexto político e tecnológico podem alterar os efeitos da exposição.

Solicitações de correção, atualização ou retirada podem ser encaminhadas a **ileaxemap@gmail.com**. Uma política pública de governança, com prazos, critérios e modalidades de resposta, deverá acompanhar as próximas versões.

### 8.1 Campos publicados e campos retidos

A camada publicada e o payload da API obedecem à mesma regra, aplicada automaticamente no build (`scripts/privacidade.py`, chamado por `scripts/build_v5.py` e por `scripts/kv_payload_v5.py`), e não a uma limpeza manual que se perde na próxima reconstrução:

- **endereço** só é publicado quando a própria casa o enviou e autorizou o uso (`contribuicao.autorizacao`, ou a fonte `contribuicao_casa`). São 56 registros entre 8.263. Sem autorização, o campo não é publicado ainda que conste da submissão.
- **ponto de referência**, o texto que descreve o caminho até a casa, nunca é publicado: identifica a entrada e não acrescenta informação ao mapa, que já tem coordenada.
- **código de endereço do CNEFE** (`geo_cnefe.cod_unico_endereco`) não é publicado, porque é a chave que devolve rua e número na base do IBGE. A fonte e o nível de precisão permanecem.
- **dados de quem respondeu** (nome civil, telefone, e-mail) não são publicados. A ficha guarda o tipo de contribuição, a data, o canal, a relação com a casa e o teor da autorização.
- **nome de terceiro**, liderança ou ancestral citado na genealogia, só é publicado com consentimento registrado.

Cada retirada fica registrada em `data/v5/privacidade_v5.json`, com `uid`, campo, motivo e data — sem o valor retirado, que é exatamente o dado que não deve ser publicado. A versão 5 aplicou a regra a 84 ocorrências em 59 registros (17 pontos de referência, 58 códigos de endereço, 1 endereço sem autorização, 8 descrições de contribuição com nome de terceiro entre parênteses).

### 8.2 Barreira automática de publicação

A regra da seção 8.1 vale para o que o build produz. Para valer também para o arquivo que o mundo baixa — inclusive quando alguém reconstrói à mão, roda um script avulso ou edita o GeoJSON direto —, a camada e o payload passam por uma conferência própria:

```text
python3 scripts/checar_camada.py
```

O verificador (`scripts/checar_camada.py`) lê o arquivo, não o código do build, e reprova com status 1 quando encontra:

- campo proibido em qualquer profundidade — `ponto_referencia`, `cod_unico_endereco`, `telefone`, `email`, `contato`, `responsavel`, `cpf`, entre outros;
- e-mail, telefone ou CPF em qualquer valor textual, inclusive dentro de `contribuicao` e `geo_cnefe`;
- endereço publicado cujo `uid` não conste de `data/v5/enderecos_autorizados.json` — a lista nominal dos 56 registros com autorização registrada. Endereço novo exige entrada explícita nessa lista, com a autorização correspondente;
- coordenada ausente, não numérica, infinita ou fora da caixa do Brasil;
- `uid` ausente, repetido ou fora do padrão `IAX-000000`;
- divergência entre camada e payload da API (número de feições ou conjunto de `uid`).

A barreira é acionada em três pontos. O hook `scripts/hooks/pre-push` (instalado por `scripts/instalar_hooks.sh`) roda a conferência antes de qualquer `git push` e aborta o envio em caso de erro — é o ponto que age **antes** da publicação, porque o site é servido direto do branch `main`. O workflow de CI está escrito em `scripts/ci/verificacao.yml`, mas **não está ativo**: o token de publicação não tem o escopo `workflow`, que o GitHub exige para criar arquivos em `.github/workflows/`. Para ativar, basta copiar o arquivo para esse caminho com um token que tenha o escopo (ou pela interface do GitHub). E o build do payload (`scripts/kv_payload_v5.py`) já aplica `scripts/privacidade.py` antes de gravar, de modo que a API não herda defeito da camada em disco.

A conferência é de contrato, não de verdade: ela garante que nenhum campo proibido, dado pessoal ou endereço sem autorização atravesse a publicação, e não que a coordenada esteja correta, que o nome seja o da casa ou que a categoria esteja certa. Esses erros continuam dependendo de verificação humana e de conferência com as comunidades.

---

## 9. Reprodutibilidade e artefatos públicos

A reprodutibilidade da versão 2.1 é **parcial**. O repositório permite inspecionar a camada publicada, os registros consolidados, os arquivos de origem preservados para CEAO e SEMUR, a consulta OSM e as regras de detecção e remoção de falsos positivos. Contudo, não estão integralmente disponíveis os scripts que produziram a coleta Google Places, a extração CEAO, o OCR SEMUR e a consolidação inicial entre as quatro fontes.

### 9.1. Principais artefatos

| Caminho | Função |
|---|---|
| `data/terreiros_v2.geojson` | Camada carregada pela interface; 1.725 pontos na versão 2.1 |
| `data/terreiros_all_sources_v2.json` | Base consolidada com 1.959 registros, incluindo 234 sem coordenadas |
| `data/terreiros_all.geojson` | Instantâneo intermediário anterior à limpeza de falsos positivos |
| `data/falsos_positivos_suspeitos.json` | Resultado da varredura semântica inicial |
| `data/falsos_positivos_removidos.json` | Lista auditável das 499 exclusões |
| `data/ceao/terreiros_ceao_complete.json` | Registros estruturados derivados do CEAO/UFBA |
| `data/sefaz/sefaz_terreiros_complete.json` | Lista SEMUR extraída do documento cartográfico |
> O documento cartográfico da SEMUR usado no OCR **não está no repositório**: foi removido em `2a56ff0`
> (PDF de grande volume, reproduzível a partir da fonte oficial). O original é publicado pela
> Prefeitura de Salvador no GeoSalvador: <https://www.sefaz.salvador.ba.gov.br/geosalvador/home/item.html?id=1ff59c26223c43769751b874b8316e11>. Quem precisar refazer a extração por OCR
> parte desse arquivo, não de uma cópia nossa.

| `scripts/collect_osm.py` | Consulta e conversão dos dados do OpenStreetMap |
| `scan_fp.py` | Varredura de falsos positivos prováveis |
| `clean_fp.py` | Aplicação das listas de inclusão e exclusão |
| `refine_and_clean.py` | Rotinas complementares de normalização e controle geográfico |

### 9.2. Condições para reprodução integral

Uma versão plenamente reprodutível deverá acrescentar:

- scripts completos de coleta e paginação do Google Places;
- código de extração das páginas CEAO;
- procedimento documentado de OCR e revisão do mapa SEMUR;
- implementação versionada da deduplicação entre fontes;
- ambiente computacional fixado, com dependências e versões;
- dicionário de dados;
- identificadores estáveis para registros de origem e entidades consolidadas;
- testes automatizados de consistência entre metadados, arquivos e interface;
- licença ou política de reutilização definida de forma compatível com a proveniência heterogênea dos dados.

Na versão auditada, não foi localizado um instrumento único de licenciamento para o conjunto agregado. Acesso público, gratuidade de consulta e licença de redistribuição são condições distintas; as possibilidades de reutilização devem ser verificadas fonte a fonte e formalizadas para o dataset derivado.

Por envolver serviços dinâmicos e bases editáveis, reprodução não significa necessariamente obter os mesmos resultados em uma nova consulta. O objetivo apropriado é tornar repetíveis as operações, registrar as versões das fontes e explicar toda divergência entre execuções.

---

## 10. Limitações

A interpretação do Ilê Axé Map deve considerar, no mínimo, as seguintes limitações:

- **cobertura não probabilística:** as fontes não derivam de plano amostral comum;
- **viés de visibilidade digital:** comunidades com presença em plataformas, cadastros ou projetos institucionais têm maior chance de aparecer;
- **assimetria territorial:** Salvador e áreas com levantamentos específicos estão mais densamente documentadas;
- **heterogeneidade temporal:** a data de integração não corresponde à data de produção nem à atualidade de cada registro;
- **incerteza ontológica:** um “lugar” de plataforma, uma ficha institucional e uma comunidade religiosa não são unidades automaticamente equivalentes;
- **incerteza posicional:** as coordenadas possuem precisão variável e não foram todas verificadas;
- **deduplicação probabilística:** falsos agrupamentos e duplicatas residuais são possíveis;
- **validação sem padrão-ouro:** a limpeza textual não mede precisão ou revocação;
- **proveniência simplificada:** o registro final preserva uma fonte principal, não toda a rede de contribuições;
- **categorias derivadas:** os filtros da interface dependem de regras lexicais e não substituem a autodeclaração;
- **234 registros não cartografados:** a ausência de coordenadas SEMUR reduz a cobertura visual de Salvador;
- **30 ocorrências fora do recorte:** esses pontos demandam revisão territorial específica;
- **risco de reidentificação e exposição:** a agregação pode ampliar riscos já enfrentados pelas comunidades.

Essas limitações não anulam o valor documental do conjunto; elas definem o campo de inferências que ele pode sustentar legitimamente.

---

## 11. Atualização e controle de versão

O conjunto de dados deve adotar versionamento explícito. Cada nova publicação deverá registrar:

- data de extração e data de lançamento;
- fontes consultadas e suas versões, quando disponíveis;
- registros adicionados, alterados, fundidos e removidos;
- mudanças nas regras de deduplicação e classificação;
- decisões de correção ou retirada solicitadas pelas comunidades;
- alterações na granularidade espacial;
- testes de consistência executados;
- responsável pela revisão.

### Histórico público do repositório

Os arquivos GeoJSON versionados guardam o estado de cada momento: versões anteriores da camada continuam acessíveis no histórico do Git e podem conter campos que a versão atual deixou de publicar. Corrigir o histórico exigiria reescrever todos os commits, o que invalidaria os identificadores citados em publicações. Por isso a política é não reescrever: o estado publicado é o da versão vigente, e a regra de publicação passa a ser aplicada no próprio build, de modo que o campo removido não volte nas próximas versões. Quem precisar do estado histórico deve lê-lo como registro de processo, não como versão publicada.

### Procedência declarada no próprio arquivo

Até a v5, o campo `versao` dizia em que safra o registro passou — "v4" em 7.869 registros, "v5" em 231 e "v4.1_candidata" em 163 —, mas o nome se confundia com a versão da camada, e quem citava o atlas podia creditar a camada errada. O campo passa a se chamar `versao_registro`; a versão da camada fica onde não se confunde: no nome do arquivo e no bloco `metadata` da raiz do GeoJSON.

O `fonte_label` é o crédito da fonte principal e passa a usar vocabulário fechado: CEAO/UFBA, CNPJ/Receita Federal, Mapeando Axé, Google Places, OSM, SEFAZ/Salvador, CEAP/Mapa do Axé, Atlas do Axé (AM), AXÉS/LHS-UnB (DF), Contribuição da casa, Contribuição de frequentador e Terreiros do Brasil. Na migração, 5.819 registros traziam rótulo de processo no lugar do crédito: "v2_validado" (1.896 registros, que escondiam CEAO/UFBA em 1.109, Google Places em 546, SEFAZ/Salvador em 222 e OSM em 19), "Mapeando Axé (CSV)" (3.803), "OpenStreetMap" (113) e "AXÉS / LHS-UnB (DF)" (7). Rótulo fora do vocabulário é derivado de `fontes[0]`; rótulo já canônico não é reescrito, porque a ordem de `fontes` expressa prioridade de merge, não crédito.

A raiz do arquivo passa a trazer `metadata` com o significado de cada campo de procedência, a licença e o DOI, para que o GeoJSON baixado se explique sem depender do site. A conferência (`scripts/checar_camada.py`) reprova `versao` residual e rótulo fora do vocabulário; `scripts/corrigir_procedencia_v5.py` aplica a correção a arquivos já gravados e é idempotente.

### Prioridades para a próxima versão

1. documentar e testar automaticamente a regra territorial para evitar a reintrodução de registros externos ao recorte operacional;
2. reconciliar os metadados internos com as contagens efetivas dos arquivos e da interface;
3. corrigir e ampliar o vocabulário das categorias de navegação;
4. criar proveniência muitos-para-muitos entre registros de origem e entidades consolidadas;
5. realizar validação humana estratificada, com protocolo e medida de concordância;
6. avaliar a geocodificação responsável dos registros SEMUR, preservando incerteza e proteção espacial;
7. publicar política de correção, retirada e minimização de dados sensíveis;
8. completar os scripts ausentes e fixar o ambiente de reprodução.

---

## 12. Uso e citação

O conjunto é indicado para:

- pesquisa exploratória e formulação de hipóteses;
- estudos sobre cobertura e desigualdade entre infraestruturas de dados;
- documentação de proveniência e história de bases cartográficas;
- desenvolvimento de métodos de integração, deduplicação e auditoria de dados culturais.

Não se recomenda utilizá-lo, sem validação adicional, para:

- estimar o número total de terreiros na Bahia;
- inferir ausência de comunidades em determinado território;
- produzir ranking de municípios ou tradições;
- tomar decisões administrativas ou policiais sobre comunidades específicas;
- realizar visitas, contatos ou intervenções sem mediação ética;
- redistribuir dados pessoais ou coordenadas fora da finalidade de pesquisa.

### Equipe do projeto

**Coordenação:** Leonardo Nascimento (LABHD/UFBA).

**Pesquisadores:** Eric Brasil · Luciana Duccini · Ricardo Andrade · Rosana Moore.

**Estudantes:** Caroline Barros · Daniel Sena · Lidia Belas · Taíse Cruz.

**Design gráfico:** Ícaro Bernardes.

**Apoio e autoria:** Darlan Gomes (@abacostecnologia) · Ábaco.

Pesquisadores e estudantes estão em ordem alfabética. A coordenação responde pela concepção, curadoria e manutenção do conjunto; o design gráfico, a identidade visual e a tipografia do mapa são de Ícaro Bernardes. Darlan Gomes integra a autoria do conjunto, com apoio ao longo do desenvolvimento do projeto, e a Ábaco atuará em colaboração com o mapa. Contribuições de correção e de fichas enviadas pelas comunidades são incorporadas pela equipe.

### Citação sugerida

> NASCIMENTO, Leonardo Fernandes et al. **Ilê Axé Map: terreiros de candomblé e espaços religiosos afro-brasileiros da Bahia**. Versão 5.0. Salvador: Universidade Federal da Bahia, 2026. Disponível em: <https://labhdufba.github.io/ile-axe-map/>. Acesso em: dia mês ano.

Ao utilizar registros específicos, recomenda-se citar também a fonte de origem correspondente — OpenStreetMap, Google Places, CEAO/UFBA ou SEMUR/SEFAZ — e informar a versão do conjunto consultado.

---

## 13. Referências e fontes

- **Centro de Estudos Afro-Orientais da Universidade Federal da Bahia.** *Mapeamento dos Terreiros de Salvador*. Disponível em: <https://terreiros.ceao.ufba.br/>.
- **Receita Federal do Brasil.** *Cadastro Nacional da Pessoa Jurídica (CNPJ) — dados abertos*. Disponível em: <https://dados.gov.br/dados/conjuntos-dados/cadastro-nacional-da-pessoa-juridica---cnpj>.
- **Mapeando Axé.** Levantamento colaborativo nacional de terreiros. Disponível em: <https://www.mapeandoaxe.org.br/>.
- **CEAP — Centro de Apoio às Populações Afro-descendentes.** *Mapa do Axé*. Disponível em: <https://mapadoaxe.ceapoficial.org.br/>.
- **AxéCloud.** *Diretório de terreiros* — avaliado e não incorporado (ver Seção 3.8). Disponível em: <https://axecloud.com.br/terreiros>.
- **Atlas do Axé.** *Terreiros e templos do Amazonas* — incorporado na v5 (ver Seção 3.9). Disponível em: <https://atlasdoaxe.lovable.app/>.
- **Laboratório de Habilidades Sociais da Universidade de Brasília.** *AXÉS — comunidades* — incorporado na v5 (ver Seção 3.10). Disponível em: <https://lhs.unb.br/axes-social>.
- **Terreiros do Brasil.** Plataforma colaborativa de cadastro de terreiros — coletada e não incorporada (ver Seção 3.11). Disponível em: <https://www.terreirosdobrasil.com.br/>.
- **Instituto Brasileiro de Geografia e Estatística (IBGE).** Centróides municipais, utilizados na validação de coordenadas por município (tolerância de até 60 km). Disponível em: <https://www.ibge.gov.br/>.
- **OpenStreetMap contributors.** *OpenStreetMap*. Disponível em: <https://www.openstreetmap.org/>.
- **Overpass API.** Interface de consulta ao OpenStreetMap. Disponível em: <https://overpass-api.de/>.
- **Nominatim.** Serviço de geocodificação do OpenStreetMap, utilizado na localização de registros do CNPJ e do AXÉS/LHS-UnB. Disponível em: <https://nominatim.openstreetmap.org/>.
- **Prefeitura Municipal de Salvador — Secretaria Municipal da Reparação.** Mapa cartográfico de terreiros de Salvador, 2020. Documento distribuído pela infraestrutura geográfica da SEFAZ/Salvador. Disponível em: <https://www.sefaz.salvador.ba.gov.br/geosalvador>.
- **Google.** *Places API e Geocoding API*. Fontes de registros de lugares e de revalidação de coordenadas consultadas no processo de coleta.
- **Laboratório de Humanidades Digitais da UFBA.** Repositório do projeto. Disponível em: <https://github.com/LABHDUFBA/ile-axe-map>.

---

*Documento revisto a partir dos arquivos públicos da versão 1.3, commit `be63bf88046276d10ade2e27b220550de8288182`, auditado em 25 de julho de 2026.*

*Seções 3.5 a 3.10 e lista de referências atualizadas em 24 de novembro de 2026; Atlas do Axé e AXÉS/LHS-UnB integrados à camada publicada na v5, em 25 de novembro de 2026.*
