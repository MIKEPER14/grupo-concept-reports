# Atualização semanal do report (segunda-feira, antes das 08:00)

Procedimento para o Claude seguir todas as segundas-feiras de manhã. O objetivo é deixar a folha
do report atualizada até domingo e gravar `data/report.json` neste repositório. O envio do email
é feito pelo GitHub Actions às 08:00; **não enviar nenhum email a partir daqui**.

## Ficheiros e contas

- Report (Google Sheets): `1mjn_qNvP0_-JEC_Pb516U_yH5kmVUjd43shs5TO1EII`
  - Abas: `Report`, `Qualidade das leads`, `Keywords Google`, `Curva de leads`, `Dados Meta`,
    `Dados Google Ads`, `Dados GA4`, `Dados LinkedIn`, `Leads`
- Registo de leads (Google Sheets, só leitura): `1lfTdEZlUaSkEypMJUEfNHT3ZqYJbZS2F1uIgshTQmnQ`
  - Abas: `Body Concept` e `Depil Concept`; datas em formato americano (`11/16/26 04:34PM`)
- Leitura e escrita das folhas: Zapier, app Google Sheets, pedidos diretos à API
  (`_zap_raw_request`), ligação "Google Sheets dx.mikeper@gmail.com #2".
- Windsor:
  - Google Ads: conector `google_ads`, conta `983-032-9669` (campanhas com `DEPIL` no nome → DepilConcept;
    as restantes → BodyConcept)
  - LinkedIn: conector `linkedin`, conta `514108302` (campanhas com `[DC]` → DepilConcept; `[BC]` → BodyConcept)
  - Search Console: conector `searchconsole`, sites `https://franchising.bodyconcept.pt/` e
    `https://franchising.depilconcept.pt/`
  - GA4: conector `googleanalytics4`, contas `559326223` (Body Concept) e `559332522` (Depil Concept)
  - Meta: conector `facebook`, filtro `account_name = "Franchising BC e DC"`

## Passos

1. **Período.** Fim = ontem (domingo). O início (`Report!B2`) não muda.
2. **Ler o estado atual** das quatro abas de dados e ver a última data de cada uma.
   **Voltar a puxar também os últimos 4 dias já lançados** e corrigir essas linhas: o último dia
   pode ter sido lançado a meio (dia incompleto) e as plataformas revêem valores recentes.
3. **Dados Meta** (`date, campaign, spend, impressions, clicks, actions_lead`): acrescentar as linhas
   dos dias em falta. Marca: campanha com `BODY` → BodyConcept; com `DEPIL` → DepilConcept.
4. **Dados Google Ads** (`date, campaign, spend, impressions, clicks, conversions`): acrescentar os
   dias em falta, marca BodyConcept. Se uma campanha mudou de nome, atualizar o nome nas linhas antigas.
5. **Dados GA4** (`date, account_name, session_source_medium, sessions`, filtro `organic`):
   acrescentar só linhas de origem orgânica.
5a. **Dados LinkedIn** (`date, campaign, spend, impressions, clicks, oneclickleads`): acrescentar os dias em
   falta à aba `Dados LinkedIn` (mesmas colunas da aba `Dados Meta`). Se o LinkedIn indicar leads
   (`oneclickleads` > 0) sem linha no registo, acrescentar à aba Leads "Lead formulário LinkedIn (n)",
   canal `LinkedIn`, Por verificar.
5b. **Keywords Google** (aba `Keywords Google`, valores do período completo, reescritos todas as semanas):
   - Google Ads: `campaign, keyword_text, keyword_match_type, spend, impressions, clicks, conversions`
     desde o início do período; ordenar por conversões e depois por cliques; só linhas com cliques.
     As campanhas Performance Max vêm sem keyword: ficam numa linha "(Performance Max · sem keywords)".
     As keywords não somam o total das campanhas de pesquisa: pedir também `campaign, spend, clicks, conversions`
     e acrescentar por campanha uma linha "(sem keyword atribuída)" com a diferença, para o Total bater
     com a aba `Dados Google Ads`.
   - Search Console: `site, query, clicks, impressions, position`; 10 pesquisas por marca, por cliques
     e depois por impressões. Atualizar as datas nos dois títulos.
6. **Leads.** Acrescentar as leads novas do registo (ignorar linhas sem nome). Colunas:
   data e hora, marca, nome, canal, qualidade, concelho.
   - **Canal:** cruzar a hora da lead com as visitas a `/obrigado/` no GA4
     (`date_hour_minute, session_source_medium, page_path`, mesmo minuto ou o seguinte).
     `google / cpc` → Google Adwords; `fb|ig|an / paid` → Meta Business; `organic` e tráfego direto → Orgânico.
     Sem visita registada: usar o canal mais provável pelas sessões dessa hora.
   - **Qualidade:** o registo de leads tem uma coluna de estado preenchida pela equipa (a primeira coluna a seguir aos
     consentimentos e ao IP, sem cabeçalho: L na aba `Body Concept`, J na `Depil Concept`; confirmar
     a posição, porque já mudou). Usá-la sempre que existir:
     `ativa`/`ativo` → `Válida`; `inativo/spam` → `Spam / teste`; `a validar` → `Por verificar`.
     Rever também o estado das leads já lançadas e corrigir a qualidade das que mudaram.
   - **Sem estado no registo:** `Spam / teste` quando o nome não bate com o email, o telefone é
     inválido ou negativo, a localidade não é portuguesa ou é uma morada, e a hora é de madrugada
     via Google Ads. `Válida` quando nome, email e telemóvel português são coerentes.
     `Por verificar` nos casos duvidosos.
   - **Duplicados:** a mesma pessoa a submeter várias vezes seguidas conta como uma lead.
   - **Leads do formulário Meta:** aparecem no registo com a data em formato `AAAA-MM-DD HH:MM:SS`
     e sem a coluna "como pretende participar". Canal Meta Business. Se o Meta indicar leads
     (`actions_lead` > 0) sem linha no registo, acrescentar "Lead formulário Meta (n)", Por verificar.
     A mesma pessoa no formulário Meta e no site no mesmo dia conta como uma lead Meta Business.
   - Leads com data posterior ao fim do período ficam para a semana seguinte.
7. **Datas:** escrever datas como números de série (RAW) e copiar o formato da linha anterior
   (`copyPaste` com `PASTE_FORMAT`). A aba `Dados Meta` tem um filtro nas linhas 1 a 25: não usar
   essas linhas como origem do formato.
8. **Report:** atualizar `Report!B3` (fim do período), o título em `A1` e o nome do ficheiro
   ("Report Leads Franchising Grupo Concept · 20 Out a DD Mmm AAAA (simplificado)").
9. **Mês novo.** Se o fim do período entrar num mês sem bloco na aba Report, correr
   `python tools/add_month_block.py AAAA MM LINHA` (linha = início do último bloco + 10) e enviar
   os dois JSON gerados em `out/` (primeiro o de formato, depois o de valores).
9b. **Investimento diário atual.** Colunas C e I do bloco do mês em curso: soma dos orçamentos diários das
    campanhas ativas por marca e origem (Meta: `adset_daily_budget` em cêntimos dos conjuntos com
    `adset_effective_status` ACTIVE; Google Ads: `budget_amount` das campanhas ENABLED; LinkedIn:
    `campaign_daily_budget_amount` das campanhas ACTIVE; usar `date_preset` `last_3dT` e `force_refresh`).
    Os blocos de meses anteriores ficam a 0.
9a. **Qualidade das leads.** A aba `Qualidade das leads` calcula-se sozinha (total, válidas, por verificar
    e spam, por origem e por mês). Num mês novo, inserir uma linha antes do Total da tabela mensal,
    copiar as fórmulas da linha anterior e pôr o primeiro dia do mês na coluna K (oculta).
10. **Verificar.** Reler `Report!A1:M` e `Curva de leads!A:E`: sem erros (`#REF!`, `#N/A`, ...),
    a soma das leads dos blocos igual ao número de linhas da aba Leads, e a última data da curva
    igual ao fim do período.
11. **Gravar `data/report.json`** e fazer commit e push para `main`:
    - `period_start`, `period_end`, `updated_at` em `AAAA-MM-DD`
    - `report_rows`: os valores de `Report!A1:M` tal como aparecem na folha
    - `curve`: uma linha por dia `["AAAA-MM-DD", válidas acumuladas, spam acumulado]`
    - `quality_rows`: os valores de `Qualidade das leads!A1:I` tal como aparecem (as duas tabelas,
      com a linha vazia entre elas); o total tem de bater com o número de linhas da aba Leads
    - `keywords_ads`: `Keywords Google!A1:G` até à linha Total; `keywords_organic`: a tabela do
      Search Console (título, cabeçalho e linhas, colunas A a E)
    - Confirmar com `SO_PDF=1 python send_report.py` que o PDF é gerado sem erros.

## Se algo falhar

Se uma fonte de dados não responder ou os totais não baterem, **não alterar `data/report.json`**.
Sem dados até domingo, o GitHub não envia nada ao cliente e manda um alerta para o remetente.
