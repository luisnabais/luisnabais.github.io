Title: De Lisboa a Benidorm e volta num Model 3: uma viagem em números
Slug: lisbon-benidorm-model-3-road-trip
Date: 2026-11-27 10:00
Modified: 2026-11-28
Lang: pt
Category: Electric Mobility
Tags: tesla, model-3, road-trip, teslamate, charging
Summary: Pouco mais de 2000 km entre Portugal e Espanha num Tesla Model 3 Long Range RWD, com cada troço e cada paragem num Supercharger medidos pelo TeslaMate: consumos, tempos de carregamento e quanto custou tudo.

No fim de setembro fiz a viagem da zona de Lisboa até Benidorm, ida e volta, no meu Tesla Model 3 Long Range RWD (2026). A "ansiedade de autonomia" continua a ser a primeira pergunta que me fazem sobre carros elétricos em viagens longas, por isso, em vez de dizer "correu bem", aqui ficam os dados.

Tudo o que se segue vem do [TeslaMate](https://github.com/teslamate-org/teslamate), o data logger self-hosted que tenho a correr no meu homelab e que regista cada viagem e cada carregamento diretamente a partir do carro.

> **Sobre os dados:** por uma questão de privacidade, deixei de fora as datas exatas, as moradas e as deslocações locais (perto de casa e dentro de Benidorm). As distâncias começam e acabam na zona de Lisboa. O consumo é a estimativa do TeslaMate, com base na descida da autonomia (rated range); a energia e os custos de carregamento são por sessão, tal como foram registados.

## A viagem num relance

<ul class="stat-grid">
    <li><span class="stat-label">Distância</span><span class="stat-value">2033<span class="stat-unit">km</span></span></li>
    <li><span class="stat-label">Consumo médio</span><span class="stat-value">15,2<span class="stat-unit">kWh/100 km</span></span></li>
    <li><span class="stat-label">Custo dos carregamentos</span><span class="stat-value">102 €<span class="stat-unit">(5,02 €/100 km)</span></span></li>
    <li><span class="stat-label">Paragens em Superchargers</span><span class="stat-value">7<span class="stat-unit">3h14 no total</span></span></li>
</ul>

- **Ida:** 996 km em dois dias, com uma pernoita entre Mérida e Manzanares. 10h17 de condução e 77 minutos a carregar.
- **Regresso:** 1037 km num só dia, cerca de 12h40 desde Benidorm até à zona de Lisboa. 10h24 de condução e 1h57 a carregar.
- **Energia:** 286 kWh carregados em Superchargers, a uma média de **0,356 €/kWh**.
- **Portagens:** cerca de 28 €, todas em Portugal: 22 € na ida (Lisboa a Elvas) e 6 € no regresso (Castelo Branco a Lisboa). Nenhuma portagem em Espanha.
- **Carga:** quatro pessoas a bordo e as duas bagageiras, frontal e traseira, totalmente cheias.
- **Condução:** sempre no limite de velocidade, a 120 km/h em autoestrada sempre que possível. Nunca abrandei para poupar bateria.
- **Temperaturas:** entre 21 e 36 °C lá fora, com o ar condicionado sempre ligado nos 22 °C, a viagem toda.

## Consumo, troço a troço

<div class="trip-chart" data-chart="consumption" data-trip="2026-09-benidorm"></div>
<p class="chart-caption">Passa o rato por cima de uma barra para ver distância, velocidade, temperatura e energia gasta.</p>

| Troço | km | Tempo | km/h | °C | kWh/100 km | Bateria |
|:--|--:|--:|--:|--:|--:|--:|
| **Ida** | | | | | | |
| Zona de Lisboa → Mérida | 291 | 2h38 | 111 | 24 | 15,5 | 87% → 32% |
| Mérida → Manzanares (com pernoita) | 328 | 3h53 | 84 | 21 | 14,2 | 80% → 23% |
| Manzanares → Villar de Chinchilla | 204 | 2h05 | 98 | 25 | 16,8 | 68% → 26% |
| Villar de Chinchilla → Benidorm | 173 | 1h41 | 103 | 26 | 13,3 | 84% → 56% |
| **Regresso** | | | | | | |
| Benidorm → Villar de Chinchilla | 173 | 1h43 | 101 | 27 | 18,3 | 54% → 15% |
| Villar de Chinchilla → Ocaña | 256 | 2h15 | 114 | 31 | 14,5 | 74% → 29% |
| Ocaña → Oropesa | 183 | 1h55 | 96 | 36 | 14,2 | 80% → 48% |
| Oropesa → Castelo Branco | 236 | 2h44 | 86 | 36 | 15,0 | 77% → 34% |
| Castelo Branco → Zona de Lisboa | 190 | 1h47 | 106 | 23 | 15,4 | 96% → 60% |

O que salta à vista:

- **A altitude pesa mais do que a velocidade.** A mesma estrada entre Benidorm e Villar de Chinchilla custou **18,3 kWh/100 km** a subir e apenas **13,3** a descer. Benidorm está ao nível do mar e o planalto de La Mancha fica várias centenas de metros acima; essa subida nota-se claramente nos números, e a descida devolve a maior parte.
- **A velocidade importa menos do que eu esperava, com estas temperaturas.** O troço mais rápido (Villar de Chinchilla → Ocaña, 114 km/h de média) ficou nos 14,5 kWh/100 km, abaixo da média da viagem. Em autoestradas longas e planas, o Model 3 é impressionantemente eficiente, mesmo carregado até cima e a rolar no limite dos 120 km/h.
- **O calor custa pouco.** Ocaña → Oropesa foi feito com 36 °C e o ar condicionado a trabalhar a fundo, e mesmo assim ficou nos 14,2 kWh/100 km. Arrefecer o habitáculo é uma fatia pequena da energia, comparado com a aerodinâmica e a altitude.

## Carregamentos

<div class="trip-chart" data-chart="soc" data-trip="2026-09-benidorm"></div>
<p class="chart-caption">Nível de bateria em função da distância percorrida. Cada salto é uma paragem num Supercharger; passa o rato por cima de um marcador para ver os detalhes.</p>

| Supercharger | Bateria | kWh | Tempo | Custo | €/kWh |
|:--|--:|--:|--:|--:|--:|
| **Ida** | | | | | |
| Mérida (ES) | 32% → 80% | 39,0 | 26 min | 11,34 € | 0,290 |
| Manzanares (ES) | 25% → 69% | 35,3 | 19 min | 11,75 € | 0,333 |
| Villar de Chinchilla (ES) | 26% → 84% | 47,2 | 32 min | 15,80 € | 0,335 |
| **Regresso** | | | | | |
| Villar de Chinchilla (ES) | 15% → 74% | 48,1 | 26 min | 17,50 € | 0,364 |
| Ocaña (ES) | 29% → 80% | 41,7 | 27 min | 15,03 € | 0,360 |
| Oropesa (ES) | 48% → 77% | 24,1 | 16 min | 8,58 € | 0,356 |
| Castelo Branco (PT) | 34% → 96% | 51,0 | 48 min | 22,04 € | 0,432 |

Algumas notas da estrada:

- **As paragens coincidiram com as pausas.** A maioria das paragens durou entre 16 e 30 minutos, mais ou menos o tempo de um café, uma ida à casa de banho e esticar as pernas. Nunca fiquei à espera do carro: sempre que voltei, já tinha mais carga do que a necessária para o troço seguinte.
- **Castelo Branco foi uma paragem para jantar, não para carregar.** Chegámos a Portugal cheios de fome e fomos comer uns bifes à Portugália, no Fórum Castelo Branco, mesmo ao pé dos Superchargers, e deixei o carro a carregar durante o jantar todo. É por isso que foi até aos 96%, muito mais do que o necessário: cheguei à zona de Lisboa com 60%. Acima dos 80% o carregamento abranda muito (64 kW de média nessa sessão, contra 90 a 115 kW nas outras), mas não nos custou um minuto. Foi, ainda assim, a paragem mais cara da viagem: 0,432 €/kWh, contra 0,29 a 0,36 € em Espanha.
- **Não foi preciso carregar durante a pernoita.** Saí de Mérida com 80%, o que chegou para ir até Manzanares no dia seguinte e ainda sobrarem 23%.
- **Quase nenhuma perda parado.** O carro esteve quase uma semana parado em Benidorm e perdeu apenas cerca de 1% de bateria.
- **Chegar com pouca bateria não é problema quando o carregador está planeado.** No regresso cheguei a Villar de Chinchilla com 15%. É margem mais do que suficiente quando a navegação do carro te leva a um Supercharger e mostra a percentagem prevista à chegada.

## Na estrada

- **Mérida → Manzanares: estradas nacionais às escuras.** Grande parte deste troço foi feito em estradas nacionais, nem sempre no melhor estado, mas sempre muito vazias e muito escuras. Sem iluminação nenhuma, os faróis atraíam os insetos, e acertei em milhares deles. Sem exagero: cheguei ao destino com a frente do carro toda suja. É também o troço mais lento da tabela (84 km/h de média), o que ajuda a explicar o consumo baixo.
- **Um caminho diferente no regresso.** Na volta viemos por outro caminho, maioritariamente em autoestrada. Mas, ao aproximarmo-nos de Portugal, a autoestrada do lado espanhol estava em péssimo estado: fizemos muitos quilómetros na via da esquerda, sem ninguém na da direita, porque a via da direita estava muito degradada, provavelmente por causa dos camiões. É o troço Oropesa → Castelo Branco, o segundo mais lento da viagem (86 km/h de média).

## Zonas de baixas emissões: informa-te antes de ir

Muitas cidades espanholas têm agora zonas de baixas emissões (*Zonas de Bajas Emisiones*, ZBE), e Benidorm é uma delas. O acesso é normalmente controlado por câmaras que leem as matrículas. Um carro elétrico pode, em regra, entrar, mas um carro com matrícula estrangeira não tem o selo ambiental espanhol, por isso o sistema não sabe que é elétrico, a menos que a matrícula tenha sido registada previamente. Se saltares esse passo, arriscas-te a receber uma multa em casa semanas depois.

As regras e o processo de registo mudam de cidade para cidade, por isso consulta o site oficial de cada município onde vais entrar antes da viagem.

Para Benidorm, estes foram os dois sites que usei:

- [Visit Benidorm: Zona de Baixas Emissões (ZBE)](https://pt.visitbenidorm.es/ver/8201/zona-de-bajas-emisiones-en-benidorm-zbe.html/)
- [RACE: mapa da ZBE de Benidorm](https://www.race.es/zonas-de-bajas-emisiones/mapa-zbe-benidorm) (em espanhol)

No meu caso, contactei o hotel, o município de Benidorm e o parque de estacionamento antes de partir, para garantir que estavam todos alinhados e que, mal eu lá chegasse, ficaria tudo devidamente registado. No final, o hotel registou a matrícula do carro e tratou da autorização por nós.

## Valeu a pena?

Em dinheiro, claramente: 102 € em carregamentos para pouco mais de 2000 km, ou cerca de **5 € por cada 100 km** (sem contar a diferença entre os 87% com que saí e os 60% com que voltei). Para comparar, um carro a gasóleo a gastar 5,0 L/100 km custaria **9 € por cada 100 km a 1,80 €/L** (mais ou menos o preço atual do gasóleo), ou **10 € por cada 100 km a 2,00 €/L** (o preço nas bombas mais baratas na altura da viagem). Ou seja, entre 183 € e 203 € para a mesma viagem, cerca do dobro. As portagens (cerca de 28 €) seriam iguais para os dois carros, por isso deixei-as fora da comparação.

Em tempo, o custo foram cerca de três horas a carregar em três dias de condução. Todo esse tempo coincidiu com pausas que teríamos feito de qualquer forma, para café, almoço ou jantar, por isso, na prática, os carregamentos não acrescentaram tempo nenhum à viagem.

Para mim, o resultado mais interessante são os próprios dados: ver em números o quanto a altitude pesa mais do que a velocidade ou a temperatura. Vou continuar a fazer estes relatórios nas próximas viagens, e as ferramentas que uso para isso (um pequeno script que transforma os dados do TeslaMate em números anonimizados por troço) vão provavelmente ter direito a um post próprio.
