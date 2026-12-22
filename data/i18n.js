/* Ilê Axé Map — camada de idioma (PT padrão, EN opcional).
 *
 * Princípio: o HTML e o JS continuam escritos em português. Esta camada só troca o
 * que aparece na tela, guardando o original para poder voltar. Nada de terceiro,
 * nada de CDN: um dicionário e um caminhador de nós.
 *
 * - phrases: texto exato (nó de texto inteiro, sem substring) — não corrompe nome de casa.
 * - regex: frases montadas por concatenação (contagens, "Abrir detalhes de X").
 * - blocks: prosa longa, trocada por innerHTML inteiro, marcada no HTML com data-i18n-block.
 *
 * Glossário (decisões editoriais, não de tradutor):
 *   terreiro (pl. terreiros)  — mantido, sem tradução
 *   nação                    — mantido, com "lineage" na primeira explicação
 *   raiz                     — "root / lineage" no rótulo da ficha
 *   casa                     — "house" quando é a casa de santo
 *   axé / orixá / inquice    — mantidos
 */
(function () {
  'use strict';

  var EN = {
    phrases: {
      // ---- topbar / navegação
      'Pular para o conteúdo principal': 'Skip to main content',
      'Carregando mapa…': 'Loading map…',
      'dados em validação': 'data under review',
      'Enviar dados': 'Contribute data',
      'Sobre': 'About',
      'Filtros e lista': 'Filters and list',
      'Mapa de terreiros': 'Map of terreiros',
      'Lista de terreiros': 'List of terreiros',
      'Sobre o projeto': 'About the project',
      'Laboratório de Humanidades Digitais da UFBA': 'Digital Humanities Lab, UFBA',
      'Base nacional em processo de validação': 'National dataset under review',
      'Enviar dados de uma casa: completar, corrigir, incluir ou retirar um registro':
        'Send data for a house: complete, correct, add or remove a record',
      'Alternar tema': 'Toggle theme',
      'Tema': 'Theme',
      'Abrir filtros e lista': 'Open filters and list',
      'Fechar': 'Close',
      'Buscar por nome, município, UF ou tradição': 'Search by name, municipality, state or tradition',
      'Buscar terreiro, município, estado ou tradição…': 'Search a terreiro, municipality, state or tradition…',

      // ---- filtros e lista
      'Todos os registros': 'All records',
      'Selecionar todas': 'Select all',
      'Ocultar localizações aproximadas': 'Hide approximate locations',
      'Tradição': 'Tradition',
      'Nação': 'Nação (lineage)',
      'Fonte': 'Source',
      'Sem nação declarada': 'No nação declared',
      'Nação não informada': 'Nação not informed',
      'Não informado': 'Not informed',
      'Não especificada': 'Not specified',
      '0 terreiros': '0 terreiros',
      'registros': 'records',
      'registro': 'record',
      'total': 'total',
      'Nenhum terreiro nesta área.': 'No terreiro in this area.',
      'Limpar busca e filtros': 'Clear search and filters',
      'Não foi possível carregar os dados': 'Could not load the data',
      'Não foi possível carregar o mapa.': 'Could not load the map.',
      'Tentar novamente': 'Try again',

      // ---- ficha
      'Contribuição da casa': 'Contributed by the house',
      'Contribuição de frequentador': 'Contributed by a member of the congregation',
      'Ficha incompleta': 'Incomplete record',
      'Raiz / linhagem': 'Root / lineage',
      'Orixá / entidade regente': 'Orixá / presiding entity',
      'Fundação': 'Founded',
      'Município': 'Municipality',
      'Estado': 'State',
      'Precisão da localização': 'Location precision',
      'Google Places + OpenStreetMap': 'Google Places + OpenStreetMap',
      'Completar estas informações ↗': 'Complete this record ↗',
      'Corrigir alguma informação ↗': 'Correct information ↗',
      'Solicitar retirada deste registro ↗': 'Request removal of this record ↗',
      'Ver no OpenStreetMap ↗': 'View on OpenStreetMap ↗',
      'Localização e dados confirmados pela liderança da casa': 'Location and data confirmed by the house leadership',
      'Localização e dados confirmados pela casa': 'Location and data confirmed by the house',
      'Localização declarada em contribuição — em validação': 'Location declared in a contribution — under review',
      'Localização aproximada (centro do município) — em validação': 'Approximate location (municipality centre) — under review',
      'Coordenada fora do estado declarado — em validação': 'Coordinate outside the declared state — under review',
      'Localização em validação — não exibida no mapa por padrão': 'Location under review — hidden from the map by default',
      'Coordenada divergente — em validação': 'Divergent coordinate — under review',
      'Localização revalidada (Google Places + controle municipal)': 'Location revalidated (Google Places + municipal control)',
      'Localização revalidada (endereço oficial CNPJ, precisão de via)': 'Location revalidated (official CNPJ address, street-level precision)',
      'Localização confirmada pela equipe responsável': 'Location confirmed by the responsible team',
      'Georreferenciado pela base validada da Bahia': 'Georeferenced from the validated Bahia dataset',
      'Localização declarada pelo endereço — em validação': 'Location declared by address — under review',
      'Localização declarada pela fonte (ponto de mapa)': 'Location declared by the source (map pin)',

      // ---- painel Sobre (rótulos curtos)
      'Projeto': 'Project',
      'Equipe': 'Team',
      'Coordenação': 'Coordination',
      'Pesquisadores': 'Researchers',
      'Estudantes': 'Students',
      'Design gráfico': 'Graphic design',
      'Apoio e autoria': 'Support and authorship',
      'Contato': 'Contact',
      'Dataset': 'Dataset',
      'Versão': 'Version',
      'Modelo': 'Model',
      'Total': 'Total',
      'Com coordenada': 'With coordinates',
      'Fontes': 'Sources',
      'Quantos terreiros o mapa mostra': 'How many terreiros the map shows',
      'As nações no mapa': 'The nações on the map',
      'Colabore': 'Contribute',
      'Metodologia': 'Methodology',
      'Código': 'Code',
      'Solicitações': 'Requests',
      'Aviso': 'Notice',
      'Nota técnico-metodológica': 'Technical and methodological note',
      'Formulário de contribuição': 'Contribution form',
      'Incorporadas na v5.': 'Incorporated in v5.',
      'Avaliado e não incorporado.': 'Assessed and not incorporated.',
      'Coletado e não incorporado.': 'Collected and not incorporated.',
      'Correção de novembro de 2026.': 'November 2026 correction.',
      'Seção 3.7': 'Section 3.7',
      'Seção 3.10': 'Section 3.10',
      'metodologia': 'methodology',
      'o que pode ser enviado, campo a campo': 'what can be sent, field by field',
      'política de contribuições': 'contributions policy',
      'tradição': 'tradition',
      'nação': 'nação (lineage)',
      'raiz': 'root',
      'reparo': 'reparo'
    },

    // Frases montadas em JS. A ordem importa: a primeira que casar, vale.
    regex: [
      [/^Abrir detalhes de (.+)$/, 'Open details for $1'],
      [/^(\d+) de ([\d.]+) terreiros$/, '$1 of $2 terreiros'],
      [/^([\d.]+) de ([\d.]+) terreiros$/, '$1 of $2 terreiros'],
      [/^([\d.]+) terreiros$/, '$1 terreiros'],
      [/^([\d.]+) nesta área$/, '$1 in this area'],
      [/^([\d.]+) total$/, '$1 total'],
      [/^· mostrando (\d+)$/, '· showing $1'],
      [/^([\d.]+) precisas · ([\d.]+) aproximadas \(ocultas por padrão\)$/, '$1 precise · $2 approximate (hidden by default)'],
      [/^([\d.]+) com localização aproximada, ocultos por padrão$/, '$1 with approximate location, hidden by default'],
      [/^busca ativa · ([\d.]+) com localização aproximada, ocultos por padrão$/, 'active search · $1 with approximate location, hidden by default'],
      [/^· mostrando 200 — busque ou aproxime$/, '· showing 200 — search or zoom in'],
      [/^· aproxime p\/ filtrar área$/, '· zoom in to filter this area'],
      [/^mostrando 200 — busque ou aproxime$/, 'showing 200 — search or zoom in'],
      [/^aproxime p\/ filtrar área$/, 'zoom in to filter this area'],
      [/^([\d.]+) terreiro encontrado$/, '$1 terreiro found'],
      [/^([\d.]+) terreiros encontrados$/, '$1 terreiros found'],
      [/^([\d.]+) registros neste ponto\. Escolha um:$/, '$1 records at this point. Choose one:'],
      [/^— ([\d.]+) ocorrências$/, '— $1 occurrences'],
      [/^(.+) ocorrências$/, '$1 occurrences'],
      [/^Nação não informada · (.+) \((..)\)$/, 'Nação not informed · $1 ($2)'],
      [/^(.+) · Nação não informada · (.+) \((..)\)$/, '$1 · Nação not informed · $2 ($3)'],
      [/^(.+) · Nação não informada · (.+)$/, '$1 · Nação not informed · $2'],
      [/^(.+) · Nação não informada$/, '$1 · Nação not informed'],
      [/^([\d.]+) entidades$/, '$1 entities'],
      [/^([\d.]+) registros$/, '$1 records']
    ],

    // Prosa longa: substitui o innerHTML inteiro do elemento marcado com data-i18n-block.
    blocks: {
      'projeto': '<p>An open atlas of candomblé terreiros and Afro-Brazilian religious spaces in Brazil.</p>',

      'd-versao': '<dd>v5 (v4.8 base + Atlas do Axé/AM and AXÉS/LHS-UnB/DF; three-level taxonomy: tradition → nação → root)</dd>',
      'd-modelo': '<dd>entity ↔ occurrence (multi-source)</dd>',
      'd-total': '<dd id="dataset-total">8,264 entities</dd>',
      'd-georef': '<dd id="dataset-georef">—</dd>',
      'd-fontes': '<dd>CEAO/UFBA · CNPJ/RFB · Mapeando Axé · Google Places · OSM · SEFAZ · CEAP · Atlas do Axé (AM) · AXÉS/LHS-UnB (DF)</dd>',

      'sobre-quantos': '<p style="font-size:12.5px;line-height:1.6">The total is <strong id="sobre-total">8,264 records</strong>; by default <strong id="sobre-visiveis">5,712</strong> appear. The rest have only an approximate location — municipality centroid, an address that did not resolve, or a state diverging from the address — and stay hidden so as not to suggest a precision that does not exist. The <em>Hide approximate locations</em> checkbox decides: unchecked, all of them appear on the map. When citing an atlas number outside this page, say which of the two is being used.</p>',

      'sobre-mossoro': '<p style="font-size:12.5px;line-height:1.6"><strong>November 2026 correction.</strong> Seven hundred records from the CNPJ source had been written to a single coordinate, in the centre of Mossoró/RN, and flagged as validated — they appeared stacked on one point. They were returned to their previous state (approximate location, hidden by default) and are marked in the data with the <code>reparo</code> field. See <a href="metodologia.html#correcao-mossoro">methodology</a>.</p>',

      'sobre-niveis': '<p style="font-size:12.5px;line-height:1.55">The map organises classification in three levels: the <strong>tradition</strong> (candomblé, umbanda, jurema, tambor de mina, batuque, terecô, omoloko, among others), the <strong>nação</strong> — a way of naming shared ritual lineages and references — and the <strong>root</strong> or family, when the house declares one. A house may declare more than one tradition or nação; in that case all of them are recorded, without choosing one as definitive.</p>',

      'sobre-nacoes': '<p style="font-size:12.5px;line-height:1.55"><strong>Keto (Queto)</strong> gathers houses linked mainly to Yoruba matrices, centred on the orixás and on their own repertoires of language, songs and practices. <strong>Angola</strong> is tied to Bantu matrices of Central Africa, with references to the inquices and to ritual forms transmitted by its communities. <strong>Jeje</strong> identifies lineages related to Ewe-Fon matrices and to reverence for the voduns. <strong>Keto Angola</strong> is adopted by houses that recognise the articulation between Keto and Angola heritages. <strong>Umbanda</strong> appears as a distinct category: it is not a nação of candomblé, but an Afro-Brazilian religion with its own identity.</p><p style="font-size:12.5px;line-height:1.55">Classification is self-declared, and the map respects the way each house identifies itself.</p>',

      'sobre-colabore': '<p style="font-size:12.5px;line-height:1.55">Is your community on the map? <a href="contribuir.html"><strong>Send the house\'s data</strong></a> (<a href="colaborar.html">what can be sent, field by field</a>) — location correction, façade photo, founding year, nação and history of the terreiro. Community contributions have priority.</p>',

      'sobre-fontes': '<p style="font-size:12.5px;line-height:1.6">\n        <a href="https://terreiros.ceao.ufba.br/" target="_blank" rel="noopener">CEAO/UFBA</a> — 2,228 occurrences<br>\n        <a href="https://dados.gov.br/dados/conjuntos-dados/cadastro-nacional-da-pessoa-juridica---cnpj" target="_blank" rel="noopener">CNPJ/Receita Federal</a> — 2,492 occurrences<br>\n        <a href="https://www.mapeandoaxe.org.br/" target="_blank" rel="noopener">Mapeando Axé</a> — 4,042 occurrences<br>\n        <a href="https://www.openstreetmap.org/" target="_blank" rel="noopener">Google Places + OpenStreetMap</a> — 881 occurrences<br>\n        <a href="https://www.sefaz.salvador.ba.gov.br/geosalvador" target="_blank" rel="noopener">SEFAZ/Salvador (SEMUR)</a> — 223 occurrences<br>\n        <a href="https://mapadoaxe.ceapoficial.org.br/" target="_blank" rel="noopener">CEAP — Mapa do Axé</a> — 286 occurrences\n      </p>',

      'sobre-incorporadas': '<p style="font-size:12.5px;line-height:1.6"><strong>Incorporated in v5.</strong> New sources, with records already on the map:<br>\n        <a href="https://atlasdoaxe.lovable.app/" target="_blank" rel="noopener">Atlas do Axé</a> (Amazonas) — 172 entities (177 records in the source; two religious-goods shops excluded and one duplicate merged)<br>\n        <a href="https://lhs.unb.br/axes-social" target="_blank" rel="noopener">AXÉS — LHS/UnB</a> (DF) — 7 communities with a descriptive record (the eighth entry is the platform itself)\n      </p>',

      'sobre-axecloud': '<p style="font-size:12.5px;line-height:1.6"><strong>Assessed and not incorporated.</strong> <a href="https://axecloud.com.br/terreiros" target="_blank" rel="noopener">AxéCloud</a>: a commercial directory whose coordinates come from map platforms, with no community registration — including it would raise volume without adding independent evidence. See <a href="metodologia.html#37-axecloud">Section 3.7</a>.</p>',

      'sobre-tdb': '<p style="font-size:12.5px;line-height:1.6"><strong>Collected and not incorporated.</strong> <a href="https://www.terreirosdobrasil.com.br/" target="_blank" rel="noopener">Terreiros do Brasil</a>: 260 records collected in August 2026, preserved in the repository, outside the published layer. See <a href="metodologia.html#310-terreiros-do-brasil">Section 3.10</a>.</p>',

      'sobre-codigo': '<p>\n        <a href="https://github.com/LABHDUFBA/ile-axe-map" target="_blank" rel="noopener">github.com/LABHDUFBA/ile-axe-map</a><br>\n        LABHD/UFBA · team in the <em>Team</em> section above\n      </p>',

      'sobre-solicitacoes': '<p><a href="contribuir.html"><strong>Contribution form</strong></a> — complete, correct, add or remove a record.<br>\n      Leaders, members and anyone affected may request correction or removal of data. Removal requires no justification (up to 7 days); changes and additions within 30 days.\n      What is published, what is never published and how long the rest is kept is in the <a href="politica-de-contribuicoes.html">contributions policy</a>.</p>',

      'sobre-aviso': '<p style="font-size: 12px; color: var(--text-faint)">\n        Terreiros are a recurrent target of religious intolerance. The data consolidated here come from public sources, but aggregating them into a queryable interface lowers the cost of collection. A consent and sector-level aggregation layer is under development.\n      </p>'
    }
  };

  var lang = 'pt';
  var guardando = new WeakMap();   // nó de texto -> texto original em PT
  var blocos = new WeakMap();      // elemento -> innerHTML original em PT
  var tituloOriginal = document.title;
  var metaDesc = document.querySelector('meta[name="description"]');
  var metaOriginal = metaDesc ? metaDesc.getAttribute('content') : null;
  var observando = false;

  function normaliza(s) { return String(s == null ? '' : s).replace(/\s+/g, ' ').trim(); }

  // 5.688 -> 5,688 (e 8.242 -> 8,242). O dado não muda, só o separador de milhar.
  function separadorEN(s) { return s.replace(/\b(\d{1,3})(\.\d{3})+\b/g, function (m) { return m.replace(/\./g, ','); }); }
  function separadorPT(s) { return s.replace(/\b(\d{1,3})(,\d{3})+\b/g, function (m) { return m.replace(/,/g, '.'); }); }

  function traduzTexto(t) {
    var chave = normaliza(t);
    if (!chave || chave.length > 300) return null;
    if (Object.prototype.hasOwnProperty.call(EN.phrases, chave)) return separadorEN(EN.phrases[chave]);
    for (var i = 0; i < EN.regex.length; i++) {
      var m = chave.match(EN.regex[i][0]);
      if (m) {
        var saida = EN.regex[i][1];
        for (var g = m.length - 1; g >= 1; g--) saida = saida.split('$' + g).join(m[g]);
        return separadorEN(saida);
      }
    }
    return null;
  }

  function devePular(el) {
    if (!el || !el.closest) return false;
    if (el.closest('[data-no-i18n]')) return true;
    var tag = el.tagName;
    return tag === 'SCRIPT' || tag === 'STYLE' || tag === 'NOSCRIPT' || tag === 'CODE' || tag === 'PRE';
  }

  function aplicaTexto(raiz) {
    var w = document.createTreeWalker(raiz, NodeFilter.SHOW_TEXT, null);
    var n;
    while ((n = w.nextNode())) {
      var el = n.parentElement;
      if (!el || devePular(el)) continue;
      if (!guardando.has(n)) {
        var cru = n.nodeValue;
        var novo = traduzTexto(cru);
        if (novo === null) continue;
        // Espaço nas pontas faz parte do layout quando o texto é inline ao lado de outro nó:
        // sem isso "5.688 registros · mostrando 200" virava "records· showing 200".
        var pre = cru.match(/^\s*/)[0], pos = cru.match(/\s*$/)[0];
        guardando.set(n, cru);
        n.nodeValue = pre + novo + pos;
      }
    }
  }

  function aplicaAtributos(raiz) {
    var els = raiz.querySelectorAll ? raiz.querySelectorAll('[placeholder],[aria-label],[title],[alt]') : [];
    for (var i = 0; i < els.length; i++) {
      var e = els[i];
      if (devePular(e)) continue;
      ['placeholder', 'aria-label', 'title', 'alt'].forEach(function (a) {
        if (!e.hasAttribute(a)) return;
        var marca = 'data-pt-' + a;
        var atual = e.getAttribute(a);
        var novo = traduzTexto(atual);
        if (novo === null) return;
        if (!e.hasAttribute(marca)) e.setAttribute(marca, atual);
        e.setAttribute(a, novo);
      });
    }
  }

  // Preenche de volta os números dinâmicos que o painel calcula em tempo de carga.
  // Sem isso, um bloco em inglês congelaria "8,242" mesmo se a camada mudasse.
  var IDS_DINAMICOS = ['dataset-total', 'dataset-georef', 'sobre-total', 'sobre-visiveis'];

  function aplicaBlocos() {
    var els = document.querySelectorAll('[data-i18n-block]');
    for (var i = 0; i < els.length; i++) {
      var e = els[i], k = e.getAttribute('data-i18n-block');
      if (!EN.blocks[k]) continue;
      if (!blocos.has(e)) blocos.set(e, e.innerHTML);
      var guardados = {};
      IDS_DINAMICOS.forEach(function (id) {
        var alvo = document.getElementById(id);
        if (alvo) guardados[id] = normaliza(alvo.textContent);
      });
      e.innerHTML = EN.blocks[k];
      Object.keys(guardados).forEach(function (id) {
        var alvo = document.getElementById(id);
        if (!alvo) return;
        var traduzido = traduzTexto(guardados[id]);
        alvo.textContent = separadorEN(traduzido === null ? guardados[id] : traduzido);
      });
    }
  }

  function aplicaTudo(raiz) {
    raiz = raiz || document.body;
    aplicaBlocos();
    aplicaTexto(raiz);
    aplicaAtributos(raiz);
    document.title = 'Ilê Axé Map — Terreiros and Afro-Brazilian religious spaces of Brazil';
    if (metaDesc) metaDesc.setAttribute('content', 'An open atlas of candomblé terreiros and Afro-Brazilian religious spaces in Brazil.');
  }

  function desfaz() {
    // texto
    var w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT, null), n;
    while ((n = w.nextNode())) { if (guardando.has(n)) { n.nodeValue = guardando.get(n); } }
    // atributos
    document.querySelectorAll('[data-pt-placeholder],[data-pt-aria-label],[data-pt-title],[data-pt-alt]').forEach(function (e) {
      ['placeholder', 'aria-label', 'title', 'alt'].forEach(function (a) {
        var marca = 'data-pt-' + a;
        if (e.hasAttribute(marca)) { e.setAttribute(a, e.getAttribute(marca)); e.removeAttribute(marca); }
      });
    });
    // blocos
    document.querySelectorAll('[data-i18n-block]').forEach(function (e) {
      if (blocos.has(e)) e.innerHTML = blocos.get(e);
    });
    IDS_DINAMICOS.forEach(function (id) {
      var alvo = document.getElementById(id);
      if (alvo) alvo.textContent = separadorPT(alvo.textContent);
    });
    document.title = tituloOriginal;
    if (metaDesc && metaOriginal) metaDesc.setAttribute('content', metaOriginal);
  }

  function observa() {
    if (observando) return;
    observando = true;
    var alvos = ['rail-list', 'detail', 'viewport-label', 'filters', 'count-badge'];
    alvos.forEach(function (id) {
      var el = document.getElementById(id);
      if (!el) return;
      new MutationObserver(function (ms) {
        if (lang !== 'en') return;
        ms.forEach(function (m) {
          m.addedNodes.forEach(function (no) {
            if (no.nodeType === 1) { aplicaTexto(no); aplicaAtributos(no); }
            else if (no.nodeType === 3) { aplicaTexto(no.parentElement || document.body); }
          });
          if (m.type === 'characterData') aplicaTexto(el);
        });
      }).observe(el, { childList: true, subtree: true, characterData: true });
    });
  }

  function aplica(novo) {
    lang = (novo === 'en') ? 'en' : 'pt';
    if (lang === 'en') {
      document.documentElement.setAttribute('lang', 'en');
      aplicaTudo(document.body);
      observa();
    } else {
      document.documentElement.setAttribute('lang', 'pt-BR');
      desfaz();
    }
    document.documentElement.setAttribute('data-lang', lang);
    try { localStorage.setItem('ileaxe-lang', lang); } catch (e) {}
    var btn = document.getElementById('lang-btn');
    if (btn) {
      btn.querySelectorAll('span[data-l]').forEach(function (sp) {
        sp.setAttribute('aria-current', sp.getAttribute('data-l') === lang ? 'true' : 'false');
      });
      btn.setAttribute('aria-label', lang === 'en'
        ? 'Idioma: inglês. Mudar para português.'
        : 'Idioma: português. Mudar para inglês.');
      btn.setAttribute('title', lang === 'en' ? 'Mudar para português' : 'Switch to English');
    }
  }

  function alterna() { aplica(lang === 'en' ? 'pt' : 'en'); }

  window.I18N = {
    apply: aplica,
    toggle: alterna,
    refresh: function () { if (lang === 'en') aplicaTudo(document.body); },
    get lang() { return lang; }
  };

  // Idioma inicial: ?lang=en vence, depois a preferência salva, depois o navegador.
  function inicial() {
    var q = new URLSearchParams(location.search).get('lang');
    var salvo = null;
    try { salvo = localStorage.getItem('ileaxe-lang'); } catch (e) {}
    if (q === 'en' || q === 'pt') return q;
    if (salvo === 'en' || salvo === 'pt') return salvo;
    return 'pt';   // EN é escolha explícita: ?lang=en, clique no botão ou preferência salva.
                    // Não se deduz do navegador — o site é em português e um leitor em inglês
                    // que chega por link em PT não deve cair numa interface que não pediu.
  }

  function pronto() {
    var btn = document.getElementById('lang-btn');
    if (btn) btn.addEventListener('click', alterna);
    var ini = inicial();
    if (ini === 'en') aplica('en');
    else aplica('pt');
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', pronto);
  else pronto();
})();
