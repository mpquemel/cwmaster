# CW Master Pro — Treinador Acessível de Código Morse para Radioamadorismo

- **Autor:** Melhym Quemel (`mpquemel@gmail.com`)
- **Versão:** 1.0.0
- **Compatibilidade:** NVDA 2026.1 a 2026.3.3 (64 bits, Windows, Python 3.13+)
- **Licença:** GNU General Public License v2 (GPL v2)
- **Página do projeto:** [https://github.com/mpquemel/cwmaster](https://github.com/mpquemel/cwmaster)

---

## Sumário

- [1. O que é o CW Master Pro e para quem ele foi criado](#1-o-que-é-o-cw-master-pro-e-para-quem-ele-foi-criado)
- [2. Início rápido](#2-início-rápido)
- [3. A janela da Estação de Treinamento](#3-a-janela-da-estação-de-treinamento)
- [4. Modos de treinamento: Transmissão, Recepção e Método de Koch](#4-modos-de-treinamento-transmissão-recepção-e-método-de-koch)
- [5. Temporização PARIS, Método Farnsworth da ARRL e Áudio com Cosseno Elevado](#5-temporização-paris-método-farnsworth-da-arrl-e-áudio-com-cosseno-elevado)
- [6. Condições de banda: Ruído QRN, Desvanecimento QSB e Condições Ruins](#6-condições-de-banda-ruído-qrn-desvanecimento-qsb-e-condições-ruins)
- [7. Grupos aleatórios parametrizáveis para prática](#7-grupos-aleatórios-parametrizáveis-para-prática)
- [8. QSOs de prática, números de série de concurso e indicativo da estação](#8-qsos-de-prática-números-de-série-de-concurso-e-indicativo-da-estação)
- [9. Exportação de áudio Morse para WAV](#9-exportação-de-áudio-morse-para-wav)
- [10. Referência de atalhos de teclado](#10-referência-de-atalhos-de-teclado)
- [11. Estatísticas e predefinições salvas](#11-estatísticas-e-predefinições-salvas)
- [12. Armazenamento de dados e privacidade](#12-armazenamento-de-dados-e-privacidade)
- [13. Solução de problemas e perguntas frequentes](#13-solução-de-problemas-e-perguntas-frequentes)
- [14. Licença e créditos](#14-licença-e-créditos)

---

## 1. O que é o CW Master Pro e para quem ele foi criado

O CW Master Pro é um treinador acessível de Código Morse (CW) e sintetizador de áudio PCM em Python puro, desenvolvido especificamente para o leitor de telas NVDA. Todo o fluxo de trabalho — desde ouvir código Morse limpo com envoltória de cosseno elevado, fazer exercícios de recepção às cegas com pontuação caractere a caractere, avançar por todas as 40 lições do método de Koch, até praticar QSOs realistas de radioamadorismo e exportar faixas WAV para treino — foi projetado para oferecer operação fluida por teclado, síntese de voz e linha Braille.

O CW Master Pro foi criado para:

- **Radioamadores cegos e com baixa visão** que estão aprendendo CW do zero, desenvolvendo cópia mental (head-copy) ou se preparando para concursos sob ruído atmosférico realista de HF (QRN) e desvanecimento ionosférico (QSB).
- **Entusiastas de código Morse com ou sem deficiência visual** que desejam uma estação de CW leve e sem dependências externas dentro do NVDA, com temporização PARIS matematicamente exata e espaçamento Farnsworth oficial da ARRL.
- **Instrutores e coordenadores de clubes de radioamadores** que precisam gerar textos personalizados de treinamento, grupos aleatórios de caracteres e arquivos WAV de 44100 Hz para escuta offline.

### Requisitos do sistema

- **Leitor de telas:** NVDA `2026.1` até `2026.3.3` (64 bits, Python 3.13+).
- **Sistema operacional:** Microsoft Windows (64 bits, compatível com a sua instalação do NVDA).
- **Sem dependências externas:** O codificador Morse, o sintetizador de áudio PCM, o gerenciador de sessões e o exportador WAV são escritos 100% na biblioteca padrão do Python puro. Não é necessário acesso à internet nem pacotes externos.

### Instalação

#### Instalação pela Loja de complementos do NVDA

1. Abra o menu do NVDA pressionando `NVDA+N`.
2. Navegue até **Ferramentas** e selecione **Loja de complementos...**.
3. Vá para a aba **Complementos disponíveis**, pesquise por `cwMaster` ou `CW Master Pro` e selecione **CW Master Pro**.
4. Ative **Instalar**, aguarde a conclusão do download e reinicie o NVDA quando solicitado.

#### Instalação a partir de um arquivo `.nvda-addon`

1. Baixe `cwMaster-1.0.0.nvda-addon` para uma pasta de sua preferência.
2. Abra o arquivo diretamente pelo Explorador de Arquivos pressionando `Enter`, **ou** abra **Menu do NVDA → Ferramentas → Loja de complementos...**, ative **Instalar de uma fonte externa...** e selecione `cwMaster-1.0.0.nvda-addon`.
3. Confirme a instalação ativando **Sim** e reinicie o NVDA para que o complemento, o item no menu Ferramentas, o painel de Configurações e o atalho de teclado sejam carregados.

---

## 2. Início rápido

Siga estes passos para ouvir sua primeira transmissão em código Morse em menos de um minuto:

1. Pressione `NVDA+Alt+Shift+M` em qualquer tela do Windows, **ou** abra **Menu do NVDA (`NVDA+N`) → Ferramentas → CW Master Pro...**.
2. A janela **CW Master Pro - Estação de Treinamento em Código Morse** será aberta com o foco do teclado diretamente no campo **Texto a transmitir:**.
3. Digite uma frase de prática, por exemplo `CQ CQ DE W1AW K`, ou pressione `Ctrl+G` para gerar grupos aleatórios imediatamente.
4. Pressione `F5` (ou ative **Reproduzir (F5)**) para sintetizar e ouvir o áudio Morse. O NVDA anuncia `Transmitindo (X.X segundos).` e inicia a reprodução.
5. Pressione `F6` (ou ative **Parar (F6)**) a qualquer momento para interromper a reprodução imediatamente.
6. Pressione `F7` para diminuir a velocidade em 2 PPM (WPM) ou `F8` para aumentá-la em 2 PPM, e pressione `Esc` (ou ative **Fechar**) ao terminar — suas preferências são salvas automaticamente.

---

## 3. A janela da Estação de Treinamento

Ao abrir a janela **CW Master Pro - Estação de Treinamento em Código Morse**, o foco inicial recai sobre **Texto a transmitir:**. Você pode navegar por todos os controles com `Tab` e `Shift+Tab`, ou saltar diretamente usando as teclas de acesso padrão do Windows com `Alt`.

### Controles por seção

| Controle | Faixa / Opções | Finalidade |
|---|---|---|
| `Modo de treinamento:` | `Transmissão`, `Recepção (cópia auditiva)`, `Método de Koch` | Seleciona o fluxo ativo de treinamento. Ao alternar para `Método de Koch`, o alfabeto `Lição atual de Koch` é selecionado automaticamente. |
| `Ocultar texto (cópia às cegas)` | Caixa de seleção (desmarcada por padrão) | Oculta o texto transmitido em `Texto a transmitir:` (exibindo `[Oculto no modo de cópia às cegas]` e bloqueando a edição) nos modos `Recepção` ou `Koch`, para que a fala e o Braille não revelem a resposta. |
| `Texto a transmitir:` | Caixa de texto multilinha | Texto de origem a ser sintetizado, ou texto oculto durante a cópia às cegas. Recebe o foco inicial quando a janela é aberta. |
| `Seu texto copiado (Recepção / Koch):` | Caixa de texto multilinha | Campo onde você digita o que ouve durante os exercícios dos modos Recepção e Koch. |
| `Verificar resposta` | Botão | Avalia seu texto copiado em comparação ao texto transmitido, anuncia o relatório de precisão, atualiza as melhores pontuações de Koch e registra a sessão. |
| `Iniciar lição` | Botão | Alterna para o modo Koch, gera grupos para a lição atual de Koch, move o foco para o campo de texto copiado, anuncia os caracteres da lição e inicia a reprodução automaticamente. |
| `Próxima lição` | Botão | Avança para a próxima lição de Koch (até a Lição 40), salva o progresso e anuncia seus caracteres. |
| `Lição anterior` | Botão | Retorna à lição anterior de Koch (até a Lição 1), salva o progresso e anuncia seus caracteres. |
| Rótulo de status de Koch | Texto somente leitura | Exibe `Lição N/40: <chars> (Melhor: X%)` para a lição ativa de Koch. |
| `Grupos:` | `1` a `100` (padrão `20`) | Quantidade de grupos aleatórios gerados por **Gerar grupos (Ctrl+G)** ou **Iniciar lição**. |
| `Tamanho:` | `1` a `8` (padrão `5`) | Quantidade de caracteres em cada grupo gerado. |
| `Alfabeto:` | 5 conjuntos de caracteres (padrão `Letras (A-Z)`) | Define de qual conjunto de caracteres **Gerar grupos (Ctrl+G)** faz o sorteio. |
| `Gerar grupos (Ctrl+G)` | Botão | Gera grupos aleatórios usando a quantidade, o tamanho e o alfabeto selecionados, e limpa o campo de texto copiado. |
| `QSO de prática` | Botão | Gera um QSO realista de CW em radioamadorismo — ou uma troca de concurso se `Série de concurso` estiver marcada. |
| `Série de concurso` | Caixa de seleção (desmarcada por padrão) | Quando marcada, **QSO de prática** gera trocas de concurso com número de série sequencial de 3 dígitos (`599 001`, `599 002`, ...). |
| `Salvar predefinição (Ctrl+S)` | Botão | Solicita um nome e salva o texto atual como uma predefinição reutilizável. |
| `Gerenciar predefinições...` | Botão | Abre a janela **Gerenciar predefinições de CW** para carregar ou excluir predefinições salvas. |
| `PPM do caractere:` | `5` a `60` (padrão `20`) | Velocidade dos caracteres em palavras por minuto (PPM / WPM), determinando a duração individual dos pontos e traços. |
| `PPM Farnsworth:` | `5` a `60` (padrão `12`) | Velocidade efetiva global de palavras usando o espaçamento Farnsworth da ARRL quando configurada abaixo de `PPM do caractere:`. |
| `Tom (Hz):` | `300` a `1200` (padrão `700`) | Frequência do tom de áudio CW em Hertz. |
| `Volume (%):` | `0` a `100` (padrão `80`) | Percentual de amplitude de saída do áudio CW sintetizado. |
| `QRN / Ruído (%):` | `0` a `100` (padrão `0`) | Nível de ruído branco atmosférico de fundo. |
| `Desvanecimento QSB` | Caixa de seleção (desmarcada por padrão) | Ativa o desvanecimento ionosférico senoidal contínuo do sinal. |
| `Período QSB (s):` | `1` a `30` (padrão `6`) | Duração de um ciclo completo de desvanecimento QSB em segundos. |
| `Condições Ruins` | Botão | Alterna com um clique entre condições simuladas ruins de HF (`QRN 40%` + `QSB` ativado) e condições limpas (`QRN 0%`, `QSB` desativado). |
| `Diminuir PPM (F7)` | Botão | Reduz `PPM do caractere:` em `2` (mínimo `5`) e anuncia a nova velocidade. |
| `Aumentar PPM (F8)` | Botão | Aumenta `PPM do caractere:` em `2` (máximo `60`) e anuncia a nova velocidade. |
| `Reproduzir (F5)` | Botão | Sintetiza e reproduz o texto de `Texto a transmitir:` através do `WavePlayer` do NVDA. |
| `Parar (F6)` | Botão | Cancela imediatamente qualquer síntese ativa e interrompe a reprodução. |
| `Exportar WAV...` | Botão | Grava em fluxo contínuo o áudio Morse sintetizado em um arquivo `.wav` mono de 16 bits e 44100 Hz. |
| `Estatísticas...` | Botão | Abre a janela **CW Master Pro - Estatísticas** exibindo os totais acumulados e as últimas 10 sessões. |
| `Configurações...` | Botão | Salva as configurações atuais e abre **Configurações do NVDA → CW Master Pro**. |
| `Ajuda (F1)` | Botão | Abre este manual (`readme.html`) no seu navegador padrão. |
| `Fechar` | Botão | Interrompe a reprodução, salva todas as preferências e fecha a janela. |

---

## 4. Modos de treinamento: Transmissão, Recepção e Método de Koch

O CW Master Pro oferece três modos estruturados de treinamento selecionáveis em **Modo de treinamento:**.

### Modo Transmissão

Use **Transmissão** para ouvir qualquer texto digitado por você, carregado de uma predefinição ou gerado com **Gerar grupos (Ctrl+G)** ou **QSO de prática**. No modo Transmissão, **Texto a transmitir:** permanece sempre visível e editável. Quando a reprodução termina normalmente, a duração da sessão e a velocidade são registradas em **Estatísticas...**.

### Modo Recepção (cópia auditiva)

Use **Recepção (cópia auditiva)** para treinar o ouvido e medir sua precisão de cópia:

1. Selecione `Recepção (cópia auditiva)` em **Modo de treinamento:**.
2. Opcionalmente, marque **Ocultar texto (cópia às cegas)** para que o texto transmitido seja substituído por `[Oculto no modo de cópia às cegas]` no campo de origem e não seja lido acidentalmente pela fala ou pela linha Braille do NVDA.
3. Gere grupos de prática (`Ctrl+G`), gere um **QSO de prática** ou carregue uma predefinição. Com a cópia às cegas ativada, o foco passa automaticamente para **Seu texto copiado (Recepção / Koch):**.
4. Pressione `F5` para reproduzir. O modo Recepção insere um pequeno intervalo inicial de 350 ms para que o anúncio de voz do NVDA não se sobreponha ao primeiro caractere Morse.
5. Digite o que ouviu em **Seu texto copiado (Recepção / Koch):** (maiúsculas, minúsculas e espaços não afetam a pontuação).
6. Ative **Verificar resposta**. O CW Master Pro alinha o seu texto ao texto transmitido por correspondência de sequências (de modo que omitir uma única letra não penaliza todas as seguintes, enquanto caracteres inseridos a mais são corretamente descontados) e anuncia: `Você copiou X de Y caracteres corretamente, Z por cento.`. O resultado é salvo em **Estatísticas...**.

### Método de Koch (40 lições progressivas)

O **Método de Koch** ensina o código Morse em velocidade plena de caractere (normalmente `20 PPM` / `20 WPM`) desde o primeiro dia, para que você reconheça o ritmo de cada caractere pelo som em vez de contar pontos e traços.

- **40 lições progressivas (sequência G4FON / LCWO):** A Lição 1 começa com 2 caracteres (`K M`). Cada lição seguinte adiciona 1 novo caractere até que a Lição 40 cubra todos os 41 caracteres:

```
Lição 1:   K M
Ordem:     K M R S U A P T L O W I . N J E F 0 Y ,
           V G 5 / Q 9 Z H 3 8 B ? 4 2 7 C 1 D 6 X =
```

- **Iniciando uma lição:** Ative **Iniciar lição**. O CW Master Pro interrompe qualquer áudio ativo, alterna para `Método de Koch` e `Lição atual de Koch`, gera grupos usando seus valores atuais de **Grupos:** e **Tamanho:**, limpa e foca **Seu texto copiado (Recepção / Koch):**, anuncia `Lição N: <chars>` e inicia a reprodução automaticamente após um intervalo inicial de 350 ms.
- **Critério de avanço de 90%:** Após digitar o que copiou, ative **Verificar resposta**. Se a sua precisão for **igual ou superior a 90%**, o NVDA anuncia `Lição N concluída! Você pode avançar para a lição N+1.` (ou `Lição final 40 dominada!` na Lição 40). Se ficar abaixo de 90%, o NVDA incentiva você com `Alcance 90 por cento para avançar.`.
- **Navegação manual entre lições:** O avanço nunca ocorre sem a sua decisão. Use **Próxima lição** e **Lição anterior** sempre que estiver pronto para subir de nível ou revisar uma lição anterior. A lição atual e a melhor precisão obtida em cada lição são salvas automaticamente em `koch_progress.json`.

---

## 5. Temporização PARIS, Método Farnsworth da ARRL e Áudio com Cosseno Elevado

### Padrão exato de temporização PARIS

O CW Master Pro implementa o padrão internacional de temporização **PARIS**, no qual a palavra de referência `PARIS ` equivale exatamente a **50 unidades de ponto** (31 unidades de tons e espaços intracaractere mais 19 unidades de espaços entre caracteres e entre palavras):

- **Ponto (dit):** `1200 / PPM do caractere` milissegundos (por exemplo, `60 ms` a `20 PPM`).
- **Traço (dah):** `3` unidades de ponto (`180 ms` a `20 PPM`).
- **Espaço intracaractere** (entre pontos e traços do mesmo caractere): `1` unidade de ponto.
- **Espaço entre caracteres** (entre caracteres da mesma palavra): `3` unidades de ponto.
- **Espaço entre palavras** (entre palavras): `7` unidades de ponto.

### Método Farnsworth oficial da ARRL (W1NJM)

Quando **PPM Farnsworth** é configurado abaixo de **PPM do caractere**, cada letra continua sendo enviada no ritmo preciso de **PPM do caractere**, enquanto os intervalos silenciosos entre caracteres e entre palavras são alongados proporcionalmente para que a velocidade efetiva global de palavras corresponda exatamente a **PPM Farnsworth**:

- **Orçamento extra de espaçamento por palavra PARIS:** `Ta = (60000 / PPM Farnsworth) - (37200 / PPM do caractere)` milissegundos.
- **Espaço alongado entre caracteres:** `3 * Ta / 19` ms.
- **Espaço alongado entre palavras:** `7 * Ta / 19` ms.

**Exemplo prático (`20/10` PPM / WPM):** Com `PPM do caractere = 20` e `PPM Farnsworth = 10`, cada ponto dura `60 ms` (ritmo de caractere a 20 PPM), `Ta = 6000 - 1860 = 4140 ms`, os espaços entre caracteres passam para `653,7 ms` e os espaços entre palavras passam para `1525,3 ms` — entregando uma velocidade efetiva exata de **10 PPM**. Quando `PPM Farnsworth` é igual ou maior que `PPM do caractere`, aplica-se o espaçamento PARIS padrão na velocidade de `PPM do caractere`.

### Envoltória sem cliques em cosseno elevado

Ondas senoidais ligadas e desligadas abruptamente geram estalos audíveis ("cliques de chaveamento") no início e no fim de cada ponto e traço. O CW Master Pro molda cada tom com uma rampa suave de ataque e decaimento de 5 ms em **cosseno elevado** (`cos^2` / meia-janela de Hann), limitada automaticamente em altas velocidades para que todo tom comece e termine suavemente na amplitude zero.

### Caracteres Morse, sinais de procedimento (prosigns) e acentos suportados

O CW Master Pro implementa a tabela completa do Código Morse Internacional **ITU-R M.1677-1**:

- **Letras e dígitos:** `A–Z` e `0–9`.
- **18 sinais de pontuação padrão:** `. , ? ' ! / ( ) & : ; = + - _ " $ @`.
- **9 sinais de procedimento (prosigns) entre colchetes angulares**, transmitidos como sequências contínuas sem espaço entre caracteres: `<AR>`, `<SK>`, `<VA>`, `<BT>`, `<KN>`, `<AS>`, `<BK>`, `<SOS>` e `<HH>`.
- **13 caracteres CW latinos acentuados:** `À`, `Å`, `Ä`, `Æ`, `Ç`, `Ć`, `É`, `È`, `Ñ`, `Ö`, `Ø`, `Ü` e `ß`. Outras letras latinas acentuadas são convertidas automaticamente para sua letra ASCII base; símbolos não suportados são ignorados de forma limpa.

---

## 6. Condições de banda: Ruído QRN, Desvanecimento QSB e Condições Ruins

As bandas reais de HF do radioamadorismo raramente são silenciosas. O CW Master Pro permite treinar seu ouvido para recepção em condições reais:

- **QRN / Ruído (%) (`0–100%`):** Mistura estática atmosférica de ruído branco contínuo tanto nos tons quanto nos silêncios, usando um conjunto aleatório pré-escalonado com passos irregulares para evitar qualquer artefato repetitivo perceptível. Defina `0%` para áudio limpo de estúdio.
- **Desvanecimento QSB e Período QSB (s) (`1–30` s, padrão `6` s):** Aplica desvanecimento ionosférico senoidal suave por toda a transmissão, variando delicadamente a amplitude do sinal entre `10%` e `100%` ao longo do período configurado.
- **Alternância rápida de Condições Ruins:** Ative **Condições Ruins** para mudar imediatamente para condições desafiadoras de HF (**QRN 40%** mais **desvanecimento QSB ativado**). Ative **Condições Ruins** uma segunda vez para restaurar condições limpas de banda (**QRN 0%**, **QSB desativado**).

---

## 7. Grupos aleatórios parametrizáveis para prática

Use o gerador de grupos para criar treinos aleatórios ilimitados adaptados ao seu objetivo atual:

- **Grupos:** Escolha de `1` a `100` grupos (padrão `20`).
- **Tamanho:** Escolha de `1` a `8` caracteres por grupo (padrão `5`).
- **Alfabeto:** Escolha entre cinco conjuntos de caracteres:
  - `Letras (A-Z)` — alfabeto maiúsculo de A a Z.
  - `Números (0-9)` — apenas algarismos, ideal para reportes RST e números de série.
  - `Letras e números` — combinação alfanumérica para treino de indicativos.
  - `Letras, números e pontuação` — `A–Z`, `0–9` e `.,?/=+-@`.
  - `Lição atual de Koch` — restringe os grupos estritamente aos caracteres da sua lição ativa de Koch (aplicado automaticamente sempre que `Modo de treinamento:` for `Método de Koch`).

Pressione `Ctrl+G` ou ative **Gerar grupos (Ctrl+G)** para criar um novo exercício. O NVDA anuncia `Gerados N grupos de M caracteres.`.

---

## 8. QSOs de prática, números de série de concurso e indicativo da estação

O CW Master Pro gera trocas realistas de radioamadorismo no ar com um único botão:

- **QSO de prática padrão:** Deixe **Série de concurso** desmarcada e ative **QSO de prática**. O CW Master Pro gera comunicados realistas com `CQ`, `CQ DX`, indicativos DX, reportes RST (`599`, `589`, `579`, `559`), nomes de operadores, cidades (QTH), equipamentos, `73` e prosigns (`<KN>`, `<BT>`, `<AR>`, `<SK>`). O NVDA anuncia `QSO de prática gerado com <indicativo>.`.
- **QSO de concurso com números de série sequenciais:** Marque **Série de concurso** e ative **QSO de prática** para gerar trocas de concurso contendo um número de série sequencial de 3 dígitos preenchido com zeros à esquerda (por exemplo, `TEST DE W1AW 599 001 001 BK`). Cada QSO de concurso incrementa e salva automaticamente o próximo número de série (`001`, `002`, `003`, ...), e o NVDA anuncia `QSO de concurso gerado com número de série NNN.`.
- **Indicativo da estação (opcional):** Abra **Menu do NVDA → Preferências → Configurações → CW Master Pro** (ou ative **Configurações...** na janela do treinador) e informe seu indicativo em **Indicativo da estação (opcional):** (dica: `Ex.: W1AW`). Por padrão este campo fica **vazio**, e os QSOs de prática usam o identificador neutro `TEST` até que você informe seu próprio indicativo.

### Referência do painel de Configurações do NVDA

Todos os valores padrão também podem ser ajustados em **Configurações do NVDA → CW Master Pro**:

| Configuração | Padrão | Faixa / Opções |
|---|---|---|
| `Indicativo da estação (opcional):` | Em branco (`""`) | Até 16 caracteres alfanuméricos maiúsculos, `/` ou `-` |
| `PPM do caractere:` | `20` | `5` a `60` |
| `PPM Farnsworth:` | `12` | `5` a `60` |
| `Frequência do tom (Hz):` | `700` | `300` a `1200` |
| `Volume (%):` | `80` | `0` a `100` |
| `QRN / Ruído (%):` | `0` | `0` a `100` |
| `Ativar desvanecimento QSB` | Desmarcada | Marcada / Desmarcada |
| `Período de desvanecimento QSB (segundos):` | `6` | `1` a `30` |
| `Contagem padrão de grupos:` | `20` | `1` a `100` |
| `Tamanho padrão do grupo:` | `5` | `1` a `8` |
| `Conjunto padrão de caracteres:` | `Letras (A-Z)` | 5 conjuntos de caracteres |
| `Próximo número de série de concurso:` | `1` | `1` a `99999` |
| `Ocultar texto transmitido no modo de recepção (cópia às cegas)` | Desmarcada | Marcada / Desmarcada |

---

## 9. Exportação de áudio Morse para WAV

Você pode salvar qualquer texto digitado, gerado ou carregado de predefinição como um arquivo de áudio padrão para praticar no celular, tocador de MP3 ou editor de áudio:

1. Digite ou gere o texto de treino e ajuste velocidade, tom, volume, QRN e QSB conforme desejar.
2. Ative **Exportar WAV...**, escolha o nome do arquivo de destino e confirme.
3. O NVDA anuncia `Exportando arquivo WAV...` enquanto o CW Master Pro renderiza o áudio em segundo plano e anuncia `Arquivo WAV exportado com sucesso.` ao concluir.

### Especificação de áudio e segurança

- **Formato:** RIFF WAVE padrão, `44100 Hz`, mono (1 canal), PCM linear de 16 bits com sinal (`s16le`).
- **Fluxo contínuo e gravação atômica:** O áudio é gravado bloco a bloco em um arquivo temporário e renomeado atomicamente ao concluir, de modo que mesmo treinos longos consomem pouca memória e fechar a janela cancela a exportação de forma limpa, sem deixar arquivos corrompidos.
- **Proteção na área de trabalho segura:** A exportação de arquivos WAV é desativada automaticamente na área de trabalho segura do Windows.

---

## 10. Referência de atalhos de teclado

### Atalhos globais do NVDA

| Atalho | Ação | Observações |
|---|---|---|
| `NVDA+Alt+Shift+M` | Abrir a janela do Treinador de Código Morse CW Master Pro | Verificado sem conflitos no NVDA `2026.3.3`. Se já estiver aberta, traz a janela para frente e coloca o foco nela. |
| *(Sem atalho por padrão)* | Abrir as configurações do CW Master Pro | Defina qualquer atalho personalizado em **Menu do NVDA → Preferências → Definir comandos → CW Master Pro**. |

### Atalhos da janela do treinador

Todos os atalhos de janela funcionam independentemente de qual controle esteja em foco dentro de **CW Master Pro - Estação de Treinamento em Código Morse**:

| Atalho | Ação |
|---|---|
| `F5` | Reproduzir / transmitir o texto atual |
| `F6` | Parar a reprodução de áudio imediatamente |
| `F7` | Diminuir PPM — reduz `PPM do caractere:` em `2` |
| `F8` | Aumentar PPM — aumenta `PPM do caractere:` em `2` |
| `Ctrl+G` | Gerar grupos aleatórios de prática |
| `Ctrl+S` | Salvar o texto atual como uma predefinição nomeada |
| `F1` | Abrir a documentação de ajuda (`readme.html`) |
| `Esc` | Parar a reprodução, salvar as configurações e fechar a janela |

---

## 11. Estatísticas e predefinições salvas

### Estatísticas de sessão

Ative **Estatísticas...** para abrir **CW Master Pro - Estatísticas**:

- **Linha de resumo geral:** Exibe `Total de sessões`, `Precisão média`, `Melhor velocidade` (PPM) e `Tempo total de prática` (segundos) considerando todas as sessões registradas (até 500 sessões mantidas internamente).
- **Sessões recentes (últimas 10):** Tabela acessível exibindo as 10 sessões mais recentes (da mais nova para a mais antiga) com as colunas **Data**, **Modo** (incluindo `Koch L<N>` para treinos de Koch), **PPM** (`Caractere/Farnsworth`), **Precisão** (`acertos/total (pct%)`, ou `N/D` em sessões de Transmissão) e **Duração**.
- **Limpar histórico:** Apaga todas as estatísticas registradas após uma caixa de confirmação acessível Sim/Não.

### Predefinições de texto salvas

- **Salvar uma predefinição:** Pressione `Ctrl+S` ou ative **Salvar predefinição (Ctrl+S)**, digite um nome descritivo (por exemplo `Chamada CQ DX` ou `Meu Indicativo`) e pressione `Enter`.
- **Carregar ou excluir uma predefinição:** Ative **Gerenciar predefinições...** para abrir **Gerenciar predefinições de CW**. Selecione uma predefinição em **Predefinições salvas:** e ative **Carregar** para colocá-la no treinador, ou ative **Excluir** (com confirmação Sim/Não) para removê-la permanentemente.

---

## 12. Armazenamento de dados e privacidade

### Onde seus dados ficam salvos

Todas as configurações e dados do usuário permanecem dentro da pasta de configuração do próprio NVDA (`<configPath>`: `%APPDATA%\nvda\` no NVDA instalado, ou `<pasta do NVDA portátil>\userConfig\` em cópias portáteis):

| Local | Conteúdo |
|---|---|
| `config.conf["cwmaster"]` | Preferências escalares do usuário (registradas via `config.configSections` no NVDA `2026.3+` e `config.conf.spec` no NVDA `2026.1`–`2026.2`). |
| `<configPath>\cwmaster\config.json` | Cópia de segurança/alternativa atômica em JSON das suas preferências escalares. |
| `<configPath>\cwmaster\koch_progress.json` | Número da lição atual de Koch (`1–40`) e melhor pontuação de precisão por lição. |
| `<configPath>\cwmaster\stats.json` | Histórico de sessões de treinamento (até 500 registros). |
| `<configPath>\cwMaster_presets.json` | Predefinições nomeadas de texto CW salvas. |

### Privacidade, segurança e desinstalação

- **100% offline:** O CW Master Pro não faz nenhuma requisição de rede e não envia qualquer telemetria.
- **Segurança em modo somente leitura e área de trabalho segura:** As gravações em disco respeitam `NVDAState.shouldWriteToDisk()`, e a exportação WAV bem como a abertura da ajuda no navegador externo são desativadas automaticamente na área de trabalho segura do Windows.
- **Dados preservados na desinstalação:** Desinstalar o CW Master Pro remove o registro da seção de configuração de forma limpa e **nunca** exclui silenciosamente seus arquivos de predefinições, progresso de Koch ou estatísticas.

---

## 13. Solução de problemas e perguntas frequentes

### Pressiono Reproduzir (F5) e não ouço nada

1. Verifique **Volume (%)** na janela do treinador (deve ser maior que `0`, padrão `80`).
2. Verifique **Tom (Hz)** (experimente `700 Hz`, bem no centro da faixa auditiva humana).
3. Certifique-se de que o texto contenha caracteres Morse válidos (`A–Z`, `0–9`, pontuação suportada ou prosigns). Caso contrário, o NVDA anuncia `Nenhum caractere Morse transmissível encontrado.`.
4. Verifique o dispositivo de saída de áudio selecionado no NVDA e o Mixer de Volume do Windows — o CW Master Pro reproduz áudio por meio do `WavePlayer` do NVDA (`AudioPurpose.SOUNDS`).

### O áudio para antes do fim, se sobrepõe ou não inicia uma segunda vez

O CW Master Pro evita transmissões sobrepostas: se o áudio já estiver tocando e você pressionar `F5`, o NVDA anuncia `A reprodução já está em andamento. Pressione F6 para parar.`. Pressione `F6` primeiro para cancelar a reprodução imediatamente e depois pressione `F5` novamente.

### Por que o texto em "Texto a transmitir:" não é lido em voz alta ou mostra "[Oculto no modo de cópia às cegas]"?

Você deixou **Ocultar texto (cópia às cegas)** marcado nos modos **Recepção (cópia auditiva)** ou **Método de Koch**. Esse recurso oculta intencionalmente a resposta para que você copie estritamente de ouvido. Desmarque **Ocultar texto (cópia às cegas)** ou alterne para o modo **Transmissão** sempre que quiser ler ou editar o texto de origem diretamente.

### Como o CW Master Pro funciona com o NVDA 2026.1 até 2026.3.3?

O CW Master Pro 1.0.0 foi desenvolvido especificamente para o NVDA 64 bits `2026.1`–`2026.3.3` (Python 3.13+). Ele usa `config.configSections` automaticamente no NVDA `2026.3+`, recorre de forma limpa a `config.conf.spec` no NVDA `2026.1`/`2026.2`, utiliza os diálogos modernos `gui.message.MessageDialog` para confirmações e adota o atalho global sem conflitos `NVDA+Alt+Shift+M`.

### Por que a velocidade Farnsworth não muda quando defino PPM Farnsworth acima de PPM do caractere?

Por definição, o espaçamento Farnsworth só reduz a velocidade efetiva alongando os intervalos entre caracteres e palavras quando `PPM Farnsworth` é **menor** que `PPM do caractere`. Se `PPM Farnsworth` for igual ou maior que `PPM do caractere`, usa-se a temporização PARIS padrão na velocidade de `PPM do caractere`.

### Por que não consigo exportar arquivos WAV ou abrir a Ajuda na tela de bloqueio / aviso do UAC?

Por segurança, o NVDA restringe caixas de diálogo de arquivos externos e a abertura de navegadores na área de trabalho segura do Windows. Retorne à sua sessão normal da área de trabalho para exportar arquivos WAV ou consultar a ajuda no navegador.

---

## 14. Licença e créditos

- **Autor:** Melhym Quemel (`mpquemel@gmail.com`)
- **Versão:** 1.0.0
- **Página do projeto:** [https://github.com/mpquemel/cwmaster](https://github.com/mpquemel/cwmaster)
- **Normas e métodos implementados:** Código Morse Internacional ITU-R M.1677-1, temporização Farnsworth oficial da ARRL (W1NJM) e a sequência clássica de 40 lições de Koch G4FON / LCWO.
- **Licença:** O CW Master Pro é software livre distribuído sob a **GNU General Public License versão 2 (GPL v2)**. Consulte o arquivo `LICENSE` incluído no complemento ou visite [https://www.gnu.org/licenses/gpl-2.0.html](https://www.gnu.org/licenses/gpl-2.0.html).
