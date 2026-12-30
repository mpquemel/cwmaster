# CW Master Pro — Treinador Acessível de Código Morse para Radioamadorismo

- **Autor:** Melhym Quemel (`mpquemel@gmail.com`)
- **Versão:** 1.0.0
- **Compatibilidade:** NVDA 2026.1 a 2026.3.3 (64 bits, Windows, Python 3.13+)
- **Licença:** GNU General Public License v2 (GPL v2)
- **Página do projeto:** [https://github.com/mpquemel/cwmaster](https://github.com/mpquemel/cwmaster)

---

## Índice

- [1. O que é o CW Master Pro e a quem se destina](#1-o-que-é-o-cw-master-pro-e-a-quem-se-destina)
- [2. Início rápido](#2-início-rápido)
- [3. A janela da Estação de Treino](#3-a-janela-da-estação-de-treino)
- [4. Modos de treino: Transmissão, Receção e Método de Koch](#4-modos-de-treino-transmissão-receção-e-método-de-koch)
- [5. Temporização PARIS, Método Farnsworth da ARRL e Áudio com Cosseno Elevado](#5-temporização-paris-método-farnsworth-da-arrl-e-áudio-com-cosseno-elevado)
- [6. Condições de banda: Ruído QRN, Desvanecimento QSB e Más Condições](#6-condições-de-banda-ruído-qrn-desvanecimento-qsb-e-más-condições)
- [7. Grupos aleatórios parametrizáveis de treino](#7-grupos-aleatórios-parametrizáveis-de-treino)
- [8. QSOs de treino, números de série de concurso e indicativo da estação](#8-qsos-de-treino-números-de-série-de-concurso-e-indicativo-da-estação)
- [9. Exportação de áudio Morse para WAV](#9-exportação-de-áudio-morse-para-wav)
- [10. Referência de atalhos de teclado](#10-referência-de-atalhos-de-teclado)
- [11. Estatísticas e predefinições guardadas](#11-estatísticas-e-predefinições-guardadas)
- [12. Armazenamento de dados e privacidade](#12-armazenamento-de-dados-e-privacidade)
- [13. Resolução de problemas e perguntas frequentes](#13-resolução-de-problemas-e-perguntas-frequentes)
- [14. Licença e créditos](#14-licença-e-créditos)

---

## 1. O que é o CW Master Pro e a quem se destina

O CW Master Pro é um treinador acessível de Código Morse (CW) e sintetizador de áudio PCM em Python puro, concebido especificamente para o leitor de ecrã NVDA. Todo o fluxo de trabalho — desde ouvir código Morse limpo com envolvente de cosseno elevado, fazer exercícios de receção às cegas com avaliação caractere a caractere, percorrer todas as 40 lições do método de Koch, até treinar QSOs realistas de radioamadorismo e exportar faixas WAV de treino — foi desenvolvido para proporcionar uma utilização fluida por teclado, síntese de voz e linha Braille.

O CW Master Pro destina-se a:

- **Radioamadores cegos e com baixa visão** que estão a aprender CW de raiz, a ganhar velocidade na cópia mental (head-copy) ou a preparar-se para concursos sob ruído atmosférico realista de HF (QRN) e desvanecimento ionosférico (QSB).
- **Entusiastas de código Morse com ou sem deficiência visual** que pretendem uma estação de CW leve e sem dependências externas dentro do NVDA, com temporização PARIS matematicamente exata e espaçamento Farnsworth oficial da ARRL.
- **Formadores e instrutores de associações de radioamadores** que pretendem gerar textos personalizados de treino, grupos aleatórios de caracteres e ficheiros WAV de 44100 Hz para escuta offline.

### Requisitos do sistema

- **Leitor de ecrã:** NVDA `2026.1` a `2026.3.3` (64 bits, Python 3.13+).
- **Sistema operativo:** Microsoft Windows (64 bits, correspondente à sua instalação do NVDA).
- **Sem dependências externas:** O codificador Morse, o sintetizador de áudio PCM, o gestor de sessões e o exportador WAV são escritos em 100% Python puro com a biblioteca padrão. Não é necessário acesso à Internet nem pacotes externos.

### Instalação

#### Instalação a partir da Loja de extras do NVDA

1. Abra o menu do NVDA premindo `NVDA+N`.
2. Navegue até **Ferramentas** e escolha **Loja de extras...**.
3. Mude para o separador **Extras disponíveis**, pesquise por `cwMaster` ou `CW Master Pro` e selecione **CW Master Pro**.
4. Ative **Instalar**, aguarde a conclusão da transferência e reinicie o NVDA quando lhe for pedido.

#### Instalação a partir de um ficheiro `.nvda-addon`

1. Transfira `cwMaster-1.0.0.nvda-addon` para uma pasta à sua escolha.
2. Abra o ficheiro diretamente a partir do Explorador de Ficheiros premindo `Enter`, **ou** abra **Menu do NVDA → Ferramentas → Loja de extras...**, ative **Instalar a partir de uma fonte externa...** e selecione `cwMaster-1.0.0.nvda-addon`.
3. Confirme a instalação ativando **Sim** e reinicie o NVDA para carregar o extra, o item no menu Ferramentas, o painel de Definições e o atalho de teclado.

---

## 2. Início rápido

Siga estes passos para ouvir a sua primeira transmissão em código Morse em menos de um minuto:

1. Prima `NVDA+Alt+Shift+M` a partir de qualquer ecrã no Windows, **ou** abra **Menu do NVDA (`NVDA+N`) → Ferramentas → CW Master Pro...**.
2. A janela **CW Master Pro - Estação de Treino de Código Morse** abre com o foco do teclado diretamente no campo **Texto a transmitir:**.
3. Escreva uma frase de treino, por exemplo `CQ CQ DE W1AW K`, ou prima `Ctrl+G` para gerar imediatamente grupos aleatórios de treino.
4. Prima `F5` (ou ative **Reproduzir (F5)**) para sintetizar e ouvir o áudio Morse. O NVDA anuncia `A transmitir (X.X segundos).` e inicia a reprodução.
5. Prima `F6` (ou ative **Parar (F6)**) em qualquer altura para interromper a reprodução de imediato.
6. Prima `F7` para diminuir a velocidade em 2 PPM (WPM) ou `F8` para aumentar em 2 PPM, e prima `Esc` (ou ative **Fechar**) quando terminar — as suas preferências são guardadas automaticamente.

---

## 3. A janela da Estação de Treino

Quando a caixa de diálogo **CW Master Pro - Estação de Treino de Código Morse** abre, o foco posiciona-se em **Texto a transmitir:**. Pode navegar por todos os controlos com `Tab` e `Shift+Tab`, ou saltar diretamente usando as teclas de atalho padrão do Windows com `Alt`.

### Controlos por secção

| Controlo | Intervalo / Opções | Finalidade |
|---|---|---|
| `Modo de treino:` | `Transmissão`, `Receção (cópia auditiva)`, `Método de Koch` | Seleciona o modo de treino ativo. Ao mudar para `Método de Koch`, o alfabeto `Lição atual de Koch` é selecionado automaticamente. |
| `Ocultar texto (cópia às cegas)` | Caixa de verificação (desmarcada por predefinição) | Oculta o texto transmitido em `Texto a transmitir:` (apresentando `[Oculto no modo de cópia às cegas]` e bloqueando a edição) nos modos `Receção` ou `Koch`, para que a fala e o Braille não revelem a resposta. |
| `Texto a transmitir:` | Caixa de edição multilinhas | Texto de origem a sintetizar, ou texto oculto durante a cópia às cegas. Recebe o foco inicial ao abrir a janela. |
| `Texto copiado (Receção / Koch):` | Caixa de edição multilinhas | Campo onde escreve o que ouve durante os exercícios de Receção e Koch. |
| `Verificar resposta` | Botão | Avalia o texto copiado face ao texto transmitido, anuncia o relatório de precisão, atualiza os melhores resultados de Koch e regista a sessão. |
| `Iniciar lição` | Botão | Muda para o modo Koch, gera grupos para a lição atual de Koch, coloca o foco no campo de texto copiado, anuncia os caracteres da lição e inicia a reprodução automaticamente. |
| `Lição seguinte` | Botão | Avança para a lição de Koch seguinte (até à Lição 40), guarda o progresso e anuncia os respetivos caracteres. |
| `Lição anterior` | Botão | Recua para a lição de Koch anterior (até à Lição 1), guarda o progresso e anuncia os respetivos caracteres. |
| Etiqueta de estado de Koch | Texto só de leitura | Apresenta `Lição N/40: <chars> (Melhor: X%)` para a lição ativa de Koch. |
| `Grupos:` | `1` a `100` (predefinição `20`) | Número de grupos aleatórios gerados por **Gerar grupos (Ctrl+G)** ou **Iniciar lição**. |
| `Tamanho:` | `1` a `8` (predefinição `5`) | Número de caracteres em cada grupo gerado. |
| `Alfabeto:` | 5 conjuntos de caracteres (predefinição `Letras (A-Z)`) | Escolhe o conjunto de caracteres de onde **Gerar grupos (Ctrl+G)** extrai os símbolos. |
| `Gerar grupos (Ctrl+G)` | Botão | Gera grupos aleatórios com o número, tamanho e alfabeto selecionados e limpa a caixa de texto copiado. |
| `QSO de treino` | Botão | Gera um QSO realista de radioamadorismo em CW — ou um intercâmbio de concurso se `Série de concurso` estiver marcada. |
| `Série de concurso` | Caixa de verificação (desmarcada por predefinição) | Quando marcada, **QSO de treino** gera intercâmbios de concurso com número de série sequencial de 3 dígitos (`599 001`, `599 002`, ...). |
| `Guardar predefinição (Ctrl+S)` | Botão | Pede um nome e guarda o texto atual como uma predefinição reutilizável. |
| `Gerir predefinições...` | Botão | Abre a janela **Gerir predefinições de CW** para carregar ou eliminar predefinições guardadas. |
| `PPM por caractere:` | `5` a `60` (predefinição `20`) | Velocidade dos caracteres em palavras por minuto (PPM / WPM), determinando a duração individual de pontos e traços. |
| `PPM Farnsworth:` | `5` a `60` (predefinição `12`) | Velocidade efetiva global de palavras usando o espaçamento Farnsworth da ARRL quando definida abaixo de `PPM por caractere:`. |
| `Tom (Hz):` | `300` a `1200` (predefinição `700`) | Frequência da tonalidade áudio CW em Hertz. |
| `Volume (%):` | `0` a `100` (predefinição `80`) | Percentagem de amplitude de saída do áudio CW sintetizado. |
| `QRN / Ruído (%):` | `0` a `100` (predefinição `0`) | Nível de ruído branco atmosférico de fundo. |
| `Desvanecimento QSB` | Caixa de verificação (desmarcada por predefinição) | Ativa o desvanecimento ionosférico sinusoidal contínuo do sinal. |
| `Período QSB (s):` | `1` a `30` (predefinição `6`) | Duração de um ciclo completo de desvanecimento QSB em segundos. |
| `Más Condições` | Botão | Comutador de um clique entre condições simuladas más de HF (`QRN 40%` + `QSB` ligado) e condições limpas (`QRN 0%`, `QSB` desligado). |
| `Diminuir PPM (F7)` | Botão | Reduz `PPM por caractere:` em `2` (mínimo `5`) e anuncia a nova velocidade. |
| `Aumentar PPM (F8)` | Botão | Aumenta `PPM por caractere:` em `2` (máximo `60`) e anuncia a nova velocidade. |
| `Reproduzir (F5)` | Botão | Sintetiza e reproduz o texto de `Texto a transmitir:` através do `WavePlayer` do NVDA. |
| `Parar (F6)` | Botão | Cancela imediatamente qualquer síntese em curso e para a reprodução. |
| `Exportar WAV...` | Botão | Escreve em fluxo contínuo o áudio Morse sintetizado para um ficheiro `.wav` mono de 16 bits e 44100 Hz. |
| `Estatísticas...` | Botão | Abre a janela **CW Master Pro - Estatísticas**, mostrando os totais acumulados e as últimas 10 sessões. |
| `Definições...` | Botão | Guarda as definições atuais e abre **Definições do NVDA → CW Master Pro**. |
| `Ajuda (F1)` | Botão | Abre este manual (`readme.html`) no seu navegador predefinido. |
| `Fechar` | Botão | Para a reprodução, guarda todas as preferências e fecha a janela. |

---

## 4. Modos de treino: Transmissão, Receção e Método de Koch

O CW Master Pro disponibiliza três modos estruturados de treino selecionáveis em **Modo de treino:**.

### Modo Transmissão

Utilize **Transmissão** para ouvir qualquer texto que introduza, carregue de uma predefinição ou gere com **Gerar grupos (Ctrl+G)** ou **QSO de treino**. No modo Transmissão, **Texto a transmitir:** está sempre visível e editável. Quando a reprodução termina normalmente, a duração da sessão e a velocidade são registadas em **Estatísticas...**.

### Modo Receção (cópia auditiva)

Utilize **Receção (cópia auditiva)** para pôr o ouvido à prova e medir a precisão da sua cópia:

1. Selecione `Receção (cópia auditiva)` em **Modo de treino:**.
2. Opcionalmente, marque **Ocultar texto (cópia às cegas)** para que o texto transmitido seja substituído por `[Oculto no modo de cópia às cegas]` no campo de origem e não possa ser lido acidentalmente pela fala ou pelo Braille do NVDA.
3. Gere grupos de treino (`Ctrl+G`), gere um **QSO de treino** ou carregue uma predefinição. Quando a cópia às cegas está ativa, o foco passa automaticamente para **Texto copiado (Receção / Koch):**.
4. Prima `F5` para reproduzir. O modo Receção acrescenta um breve intervalo inicial de 350 ms para que o anúncio de voz do NVDA não se sobreponha ao primeiro caractere Morse.
5. Escreva o que ouve em **Texto copiado (Receção / Koch):** (maiúsculas, minúsculas e espaços não afetam a pontuação).
6. Ative **Verificar resposta**. O CW Master Pro alinha o texto copiado com o texto transmitido por correspondência de sequências (para que falhar uma única letra não penalize todas as seguintes, penalizando corretamente caracteres inseridos a mais) e anuncia: `Copiou corretamente X de Y caracteres, Z por cento.`. O resultado fica guardado em **Estatísticas...**.

### Método de Koch (40 lições progressivas)

O **Método de Koch** ensina o código Morse à velocidade real por caractere (tipicamente `20 PPM` / `20 WPM`) desde o primeiro dia, para que reconheça os ritmos dos caracteres pelo som em vez de contar pontos e traços.

- **40 lições progressivas (sequência G4FON / LCWO):** A Lição 1 começa com 2 caracteres (`K M`). Cada lição seguinte acrescenta 1 novo caractere até a Lição 40 abranger todos os 41 caracteres:

```
Lição 1:   K M
Ordem:     K M R S U A P T L O W I . N J E F 0 Y ,
           V G 5 / Q 9 Z H 3 8 B ? 4 2 7 C 1 D 6 X =
```

- **Iniciar uma lição:** Ative **Iniciar lição**. O CW Master Pro interrompe qualquer áudio em curso, muda para `Método de Koch` e `Lição atual de Koch`, gera grupos usando os valores atuais de **Grupos:** e **Tamanho:**, limpa e foca **Texto copiado (Receção / Koch):**, anuncia `Lição N: <chars>` e inicia automaticamente a reprodução após um intervalo inicial de 350 ms.
- **Critério de progressão de 90%:** Depois de escrever o que copiou, ative **Verificar resposta**. Se a sua precisão for **igual ou superior a 90%**, o NVDA anuncia `Lição N aprovada! Pode avançar para a lição N+1.` (ou `Lição final 40 dominada!` na Lição 40). Se ficar abaixo de 90%, o NVDA incentiva-o com `Atinja 90 por cento para avançar.`.
- **Navegação manual entre lições:** O avanço nunca é imposto automaticamente. Utilize **Lição seguinte** e **Lição anterior** sempre que estiver pronto para subir de nível ou rever uma lição anterior. A lição atual e a melhor pontuação de precisão de cada lição são guardadas automaticamente em `koch_progress.json`.

---

## 5. Temporização PARIS, Método Farnsworth da ARRL e Áudio com Cosseno Elevado

### Norma exata de temporização PARIS

O CW Master Pro implementa a norma internacional de temporização **PARIS**, na qual a palavra de referência `PARIS ` corresponde exatamente a **50 unidades de ponto** (31 unidades de tons e espaços intracaractere mais 19 unidades de espaços entre caracteres e entre palavras):

- **Ponto (dit):** `1200 / PPM por caractere` milissegundos (por exemplo, `60 ms` a `20 PPM`).
- **Traço (dah):** `3` unidades de ponto (`180 ms` a `20 PPM`).
- **Espaço intracaractere** (entre pontos e traços do mesmo caractere): `1` unidade de ponto.
- **Espaço entre caracteres** (entre caracteres da mesma palavra): `3` unidades de ponto.
- **Espaço entre palavras** (entre palavras): `7` unidades de ponto.

### Método Farnsworth oficial da ARRL (W1NJM)

Quando **PPM Farnsworth** está definido abaixo de **PPM por caractere**, cada letra continua a ser enviada ao ritmo nítido de **PPM por caractere**, enquanto os intervalos silenciosos entre caracteres e entre palavras são prolongados proporcionalmente para que a velocidade efetiva global de palavras seja exatamente **PPM Farnsworth**:

- **Margem extra de espaçamento por palavra PARIS:** `Ta = (60000 / PPM Farnsworth) - (37200 / PPM por caractere)` milissegundos.
- **Espaço prolongado entre caracteres:** `3 * Ta / 19` ms.
- **Espaço prolongado entre palavras:** `7 * Ta / 19` ms.

**Exemplo prático (`20/10` PPM / WPM):** Com `PPM por caractere = 20` e `PPM Farnsworth = 10`, cada ponto tem `60 ms` (ritmo de caractere a 20 PPM), `Ta = 6000 - 1860 = 4140 ms`, os intervalos entre caracteres estendem-se para `653,7 ms` e os intervalos entre palavras estendem-se para `1525,3 ms` — produzindo uma velocidade efetiva exata de **10 PPM**. Quando `PPM Farnsworth` é igual ou superior a `PPM por caractere`, aplica-se o espaçamento PARIS normal à velocidade de `PPM por caractere`.

### Envolvente sem cliques em cosseno elevado

Ondas sinusoidais comutadas abruptamente provocam estalidos audíveis ("cliques de manipulação") no início e no fim de cada ponto e traço. O CW Master Pro modela cada tom com uma rampa suave de ataque e decaimento de 5 ms em **cosseno elevado** (`cos^2` / meia-janela de Hann), limitada automaticamente a velocidades elevadas para que cada tom comece e termine suavemente na amplitude zero.

### Caracteres Morse, sinais de procedimento (prosigns) e acentos suportados

O CW Master Pro implementa a tabela completa do Código Morse Internacional **ITU-R M.1677-1**:

- **Letras e algarismos:** `A–Z` e `0–9`.
- **18 sinais de pontuação padrão:** `. , ? ' ! / ( ) & : ; = + - _ " $ @`.
- **9 sinais de procedimento (prosigns) entre parênteses angulares**, enviados como sequências contínuas sem espaço entre caracteres: `<AR>`, `<SK>`, `<VA>`, `<BT>`, `<KN>`, `<AS>`, `<BK>`, `<SOS>` e `<HH>`.
- **13 caracteres CW latinos acentuados:** `À`, `Å`, `Ä`, `Æ`, `Ç`, `Ć`, `É`, `È`, `Ñ`, `Ö`, `Ø`, `Ü` e `ß`. Outras letras latinas acentuadas são convertidas automaticamente para a respetiva letra ASCII base; símbolos não suportados são ignorados de forma limpa.

---

## 6. Condições de banda: Ruído QRN, Desvanecimento QSB e Más Condições

As bandas reais de HF no radioamadorismo raramente estão silenciosas. O CW Master Pro permite-lhe treinar o ouvido para receção em condições reais:

- **QRN / Ruído (%) (`0–100%`):** Mistura estática atmosférica contínua de ruído branco tanto nos tons como nos silêncios, recorrendo a um conjunto aleatório pré-escalado com saltos irregulares para que nunca ouça repetições cíclicas artificiais. Defina `0%` para áudio limpo de estúdio.
- **Desvanecimento QSB e Período QSB (s) (`1–30` s, predefinição `6` s):** Aplica desvanecimento ionosférico sinusoidal suave ao longo de toda a transmissão, fazendo oscilar suavemente a amplitude do sinal entre `10%` e `100%` durante o período configurado.
- **Comutador rápido de Más Condições:** Ative **Más Condições** para alternar imediatamente para condições exigentes de HF (**QRN 40%** mais **desvanecimento QSB ligado**). Ative **Más Condições** uma segunda vez para repor condições limpas de banda (**QRN 0%**, **QSB desligado**).

---

## 7. Grupos aleatórios parametrizáveis de treino

Utilize o gerador de grupos para criar exercícios aleatórios ilimitados ajustados ao seu objetivo atual:

- **Grupos:** Escolha entre `1` e `100` grupos (predefinição `20`).
- **Tamanho:** Escolha entre `1` e `8` caracteres por grupo (predefinição `5`).
- **Alfabeto:** Escolha entre cinco conjuntos de caracteres:
  - `Letras (A-Z)` — alfabeto maiúsculo de A a Z.
  - `Números (0-9)` — apenas algarismos, ideal para reportes RST e números de série.
  - `Letras e números` — combinação alfanumérica para treino de indicativos.
  - `Letras, números e pontuação` — `A–Z`, `0–9` e `.,?/=+-@`.
  - `Lição atual de Koch` — restringe os grupos estritamente aos caracteres da sua lição ativa de Koch (aplicado automaticamente sempre que `Modo de treino:` estiver em `Método de Koch`).

Prima `Ctrl+G` ou ative **Gerar grupos (Ctrl+G)** para gerar um novo exercício. O NVDA anuncia `Gerados N grupos de M caracteres.`.

---

## 8. QSOs de treino, números de série de concurso e indicativo da estação

O CW Master Pro permite gerar comunicados realistas de radioamadorismo no ar com um único botão:

- **QSO de treino normal:** Deixe **Série de concurso** desmarcada e ative **QSO de treino**. O CW Master Pro gera comunicados realistas com `CQ`, `CQ DX`, indicativos DX, reportes RST (`599`, `589`, `579`, `559`), nomes de operadores, cidades (QTH), equipamentos, `73` e prosigns (`<KN>`, `<BT>`, `<AR>`, `<SK>`). O NVDA anuncia `QSO de treino gerado com <indicativo>.`.
- **QSO de concurso com números de série sequenciais:** Marque **Série de concurso** e ative **QSO de treino** para gerar intercâmbios de concurso com um número de série sequencial de 3 dígitos preenchido com zeros à esquerda (por exemplo `TEST DE W1AW 599 001 001 BK`). Cada QSO de concurso incrementa e guarda automaticamente o número de série seguinte (`001`, `002`, `003`, ...), e o NVDA anuncia `QSO de concurso gerado com número de série NNN.`.
- **Indicativo da estação (opcional):** Abra **Menu do NVDA → Preferências → Definições → CW Master Pro** (ou ative **Definições...** na janela do treinador) e introduza o seu indicativo em **Indicativo da estação (opcional):** (dica: `Por ex., W1AW`). Por predefinição este campo está **vazio**, e os QSOs de treino utilizam o indicador neutro `TEST` até introduzir o seu próprio indicativo.

### Referência do painel de Definições do NVDA

Todas as predefinições podem também ser configuradas em **Definições do NVDA → CW Master Pro**:

| Definição | Predefinição | Intervalo / Opções |
|---|---|---|
| `Indicativo da estação (opcional):` | Em branco (`""`) | Até 16 caracteres alfanuméricos maiúsculos, `/` ou `-` |
| `PPM por caractere:` | `20` | `5` a `60` |
| `PPM Farnsworth:` | `12` | `5` a `60` |
| `Frequência do tom (Hz):` | `700` | `300` a `1200` |
| `Volume (%):` | `80` | `0` a `100` |
| `QRN / Ruído (%):` | `0` | `0` a `100` |
| `Ativar desvanecimento QSB` | Desmarcada | Marcada / Desmarcada |
| `Período de desvanecimento QSB (segundos):` | `6` | `1` a `30` |
| `Número predefinido de grupos:` | `20` | `1` a `100` |
| `Tamanho predefinido do grupo:` | `5` | `1` a `8` |
| `Conjunto de caracteres predefinido:` | `Letras (A-Z)` | 5 conjuntos de caracteres |
| `Número de série de concurso seguinte:` | `1` | `1` a `99999` |
| `Ocultar texto transmitido no modo de receção (cópia às cegas)` | Desmarcada | Marcada / Desmarcada |

---

## 9. Exportação de áudio Morse para WAV

Pode guardar qualquer texto introduzido, gerado ou carregado de uma predefinição como ficheiro de áudio padrão para treinar no telemóvel, leitor de MP3 ou editor de áudio:

1. Introduza ou gere o seu texto de treino e configure a velocidade, o tom, o volume, o QRN e o QSB como pretender.
2. Ative **Exportar WAV...**, escolha o nome do ficheiro de destino e confirme.
3. O NVDA anuncia `A exportar ficheiro WAV...` enquanto o CW Master Pro gera o áudio em segundo plano e anuncia `Ficheiro WAV exportado com êxito.` ao concluir.

### Especificação de áudio e segurança

- **Formato:** RIFF WAVE padrão, `44100 Hz`, mono (1 canal), PCM linear de 16 bits com sinal (`s16le`).
- **Fluxo contínuo e escrita atómica:** O áudio é gravado bloco a bloco num ficheiro temporário e renomeado atomicamente no final, pelo que mesmo exercícios longos consomem pouca memória e fechar a janela cancela a exportação de forma limpa sem deixar ficheiros corrompidos.
- **Proteção no ambiente de trabalho seguro:** A exportação de ficheiros WAV é automaticamente desativada no ambiente de trabalho seguro do Windows.

---

## 10. Referência de atalhos de teclado

### Atalhos globais do NVDA

| Atalho | Ação | Notas |
|---|---|---|
| `NVDA+Alt+Shift+M` | Abrir a janela do Treinador de Código Morse CW Master Pro | Verificado sem conflitos no NVDA `2026.3.3`. Se já estiver aberta, traz a janela para primeiro plano e dá-lhe o foco. |
| *(Sem atalho predefinido)* | Abrir as definições do CW Master Pro | Atribua qualquer atalho personalizado em **Menu do NVDA → Preferências → Definir comandos → CW Master Pro**. |

### Atalhos da janela do treinador

Todos os atalhos da janela funcionam independentemente do controlo que tiver o foco dentro de **CW Master Pro - Estação de Treino de Código Morse**:

| Atalho | Ação |
|---|---|
| `F5` | Reproduzir / transmitir o texto atual |
| `F6` | Parar a reprodução de áudio imediatamente |
| `F7` | Diminuir PPM — reduz `PPM por caractere:` em `2` |
| `F8` | Aumentar PPM — aumenta `PPM por caractere:` em `2` |
| `Ctrl+G` | Gerar grupos aleatórios de treino |
| `Ctrl+S` | Guardar o texto atual como predefinição nomeada |
| `F1` | Abrir a documentação de ajuda (`readme.html`) |
| `Esc` | Parar a reprodução, guardar as definições e fechar a janela |

---

## 11. Estatísticas e predefinições guardadas

### Estatísticas de sessão

Ative **Estatísticas...** para abrir **CW Master Pro - Estatísticas**:

- **Linha de resumo global:** Apresenta `Total de sessões`, `Precisão média`, `Melhor velocidade` (PPM) e `Tempo total de treino` (segundos) sobre todas as sessões registadas (até 500 sessões mantidas internamente).
- **Sessões recentes (últimas 10):** Tabela acessível que apresenta as 10 sessões mais recentes (da mais recente para a mais antiga) com as colunas **Data**, **Modo** (incluindo `Koch L<N>` para exercícios de Koch), **PPM** (`Caractere/Farnsworth`), **Precisão** (`corretos/total (pct%)`, ou `N/D` em sessões de Transmissão) e **Duração**.
- **Limpar histórico:** Apaga todas as estatísticas registadas após uma caixa de diálogo acessível de confirmação Sim/Não.

### Predefinições de texto guardadas

- **Guardar uma predefinição:** Prima `Ctrl+S` ou ative **Guardar predefinição (Ctrl+S)**, escreva um nome descritivo (por exemplo `Chamada CQ DX` ou `O meu indicativo`) e prima `Enter`.
- **Carregar ou eliminar uma predefinição:** Ative **Gerir predefinições...** para abrir **Gerir predefinições de CW**. Selecione uma predefinição em **Predefinições guardadas:** e ative **Carregar** para a colocar no treinador, ou ative **Eliminar** (com confirmação Sim/Não) para a remover permanentemente.

---

## 12. Armazenamento de dados e privacidade

### Onde os seus dados são guardados

Todas as definições e dados do utilizador permanecem na pasta de configuração do próprio NVDA (`<configPath>`: `%APPDATA%\nvda\` no NVDA instalado, ou `<pasta do NVDA portátil>\userConfig\` em cópias portáteis):

| Localização | Conteúdo |
|---|---|
| `config.conf["cwmaster"]` | Preferências escalares do utilizador (registadas via `config.configSections` no NVDA `2026.3+` e `config.conf.spec` no NVDA `2026.1`–`2026.2`). |
| `<configPath>\cwmaster\config.json` | Cópia de segurança/alternativa atómica em JSON das suas preferências escalares. |
| `<configPath>\cwmaster\koch_progress.json` | Número da lição atual de Koch (`1–40`) e melhor pontuação de precisão por lição. |
| `<configPath>\cwmaster\stats.json` | Histórico de sessões de treino (até 500 registos). |
| `<configPath>\cwMaster_presets.json` | Predefinições nomeadas de texto CW guardadas. |

### Privacidade, segurança e desinstalação

- **100% offline:** O CW Master Pro não efetua pedidos de rede nem envia qualquer telemetria.
- **Segurança em modo só de leitura e ambiente de trabalho seguro:** As escritas em disco respeitam `NVDAState.shouldWriteToDisk()`, e a exportação WAV bem como a ajuda no navegador externo são desativadas automaticamente no ambiente de trabalho seguro do Windows.
- **Dados preservados na desinstalação:** Desinstalar o CW Master Pro remove o registo da respetiva secção de configuração de forma limpa e **nunca** elimina silenciosamente os seus ficheiros de predefinições, progresso de Koch ou estatísticas.

---

## 13. Resolução de problemas e perguntas frequentes

### Primo Reproduzir (F5) e não oiço nada

1. Verifique **Volume (%)** na janela do treinador (tem de ser superior a `0`, predefinição `80`).
2. Verifique **Tom (Hz)** (experimente `700 Hz`, bem no centro da audição humana).
3. Certifique-se de que o texto contém caracteres Morse válidos (`A–Z`, `0–9`, pontuação suportada ou prosigns). Caso contrário, o NVDA anuncia `Não foram encontrados caracteres Morse transmissíveis.`.
4. Verifique o dispositivo de saída de áudio selecionado no NVDA e o Misturador de Volume do Windows — o CW Master Pro reproduz áudio através do `WavePlayer` do NVDA (`AudioPurpose.SOUNDS`).

### O áudio para demasiado cedo, sobrepõe-se ou não inicia uma segunda vez

O CW Master Pro impede transmissões sobrepostas: se já estiver a decorrer uma reprodução e premir `F5`, o NVDA anuncia `A reprodução já está a decorrer. Prima F6 para parar.`. Prima primeiro `F6` para cancelar a reprodução imediatamente e, em seguida, prima novamente `F5`.

### Porque é que o texto em "Texto a transmitir:" não é lido em voz alta ou apresenta "[Oculto no modo de cópia às cegas]"?

Tem **Ocultar texto (cópia às cegas)** marcada nos modos **Receção (cópia auditiva)** ou **Método de Koch**. Esta funcionalidade oculta intencionalmente a resposta para que possa copiar apenas de ouvido. Desmarque **Ocultar texto (cópia às cegas)** ou mude para o modo **Transmissão** sempre que quiser ler ou editar o texto de origem diretamente.

### Como funciona o CW Master Pro com o NVDA 2026.1 a 2026.3.3?

O CW Master Pro 1.0.0 foi concebido especificamente para o NVDA de 64 bits `2026.1`–`2026.3.3` (Python 3.13+). Utiliza automaticamente `config.configSections` no NVDA `2026.3+`, recua de forma limpa para `config.conf.spec` no NVDA `2026.1`/`2026.2`, recorre aos diálogos modernos `gui.message.MessageDialog` para confirmações e usa o atalho global sem conflitos `NVDA+Alt+Shift+M`.

### Porque é que a velocidade Farnsworth não muda quando defino PPM Farnsworth acima de PPM por caractere?

Por definição, o espaçamento Farnsworth só abranda os intervalos entre caracteres e palavras quando `PPM Farnsworth` é **inferior** a `PPM por caractere`. Se `PPM Farnsworth` for igual ou superior a `PPM por caractere`, é utilizada a temporização PARIS normal à velocidade de `PPM por caractere`.

### Porque não consigo exportar ficheiros WAV nem abrir a Ajuda no ecrã de bloqueio / aviso de UAC?

Por motivos de segurança, o NVDA restringe diálogos de ficheiros externos e a abertura do navegador no ambiente de trabalho seguro do Windows. Regresse à sua sessão normal do ambiente de trabalho para exportar ficheiros WAV ou consultar a ajuda no navegador.

---

## 14. Licença e créditos

- **Autor:** Melhym Quemel (`mpquemel@gmail.com`)
- **Versão:** 1.0.0
- **Página do projeto:** [https://github.com/mpquemel/cwmaster](https://github.com/mpquemel/cwmaster)
- **Normas e métodos implementados:** Código Morse Internacional ITU-R M.1677-1, temporização Farnsworth oficial da ARRL (W1NJM) e a sequência clássica de 40 lições de Koch G4FON / LCWO.
- **Licença:** O CW Master Pro é software livre distribuído sob a **GNU General Public License versão 2 (GPL v2)**. Consulte o ficheiro `LICENSE` incluído com o extra ou visite [https://www.gnu.org/licenses/gpl-2.0.html](https://www.gnu.org/licenses/gpl-2.0.html).
