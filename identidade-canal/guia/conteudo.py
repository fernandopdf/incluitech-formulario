"""Texto do guia "Terço Meditado em 7 Dias" (canal Altar de Casa, @altardecasa)."""

TITULO = "Terço Meditado em 7 Dias"
SUBTITULO = ("Um guia gratuito do canal Altar de Casa para rezar o terço uma semana inteira, "
             "com uma meditação curta em cada mistério.")

COMO_USAR = [
    "Comece numa segunda-feira e reze um terço por dia, até o domingo. Cada dia traz os mistérios "
    "que a Igreja propõe para aquele dia da semana, um tema e uma meditação curta para cada mistério.",
    "Antes de cada dezena, leia a meditação devagar e fique alguns segundos imaginando a cena. "
    "Depois reze o Pai-Nosso, as dez Ave-Marias e o Glória com essa imagem no coração.",
    "O terço inteiro leva uns 20 minutos. Se num dia o tempo estiver curto, reze uma dezena bem "
    "rezada. É melhor do que cinco com pressa.",
    "No fim de cada dia há uma pergunta para levar com você e um espaço para escrever sua intenção. "
    "Se quiser, imprima o guia e use como caderno.",
]

PASSO_INTRO = "Vá com calma. Depois de dois ou três dias, a ordem fica natural."
PASSOS = [
    "Faça o sinal da cruz.",
    "Reze o Creio.",
    "Reze um Pai-Nosso, três Ave-Marias e um Glória. As três Ave-Marias pedem fé, esperança e caridade.",
    "Anuncie o primeiro mistério do dia e leia a meditação.",
    "Reze um Pai-Nosso, dez Ave-Marias e um Glória. Se quiser, acrescente a oração Ó meu Jesus.",
    "Repita os passos 4 e 5 para o segundo, o terceiro, o quarto e o quinto mistério.",
    "Termine com a Salve-Rainha e o sinal da cruz.",
]
PASSO_NOTA = ("Cada grupo de dez Ave-Marias se chama dezena. O terço tem cinco dezenas, "
              "uma para cada mistério.")

ORACOES = [
    ("Sinal da cruz", "Em nome do Pai, do Filho e do Espírito Santo. Amém."),
    ("Creio", "Creio em Deus Pai todo-poderoso, criador do céu e da terra; e em Jesus Cristo, seu único "
     "Filho, nosso Senhor, que foi concebido pelo poder do Espírito Santo; nasceu da Virgem Maria; "
     "padeceu sob Pôncio Pilatos, foi crucificado, morto e sepultado; desceu à mansão dos mortos; "
     "ressuscitou ao terceiro dia; subiu aos céus, está sentado à direita de Deus Pai todo-poderoso, "
     "donde há de vir a julgar os vivos e os mortos. Creio no Espírito Santo, na Santa Igreja Católica, "
     "na comunhão dos santos, na remissão dos pecados, na ressurreição da carne, na vida eterna. Amém."),
    ("Pai-Nosso", "Pai Nosso que estais nos céus, santificado seja o vosso nome; venha a nós o vosso "
     "reino; seja feita a vossa vontade, assim na terra como no céu. O pão nosso de cada dia nos dai "
     "hoje; perdoai-nos as nossas ofensas, assim como nós perdoamos a quem nos tem ofendido; e não nos "
     "deixeis cair em tentação, mas livrai-nos do mal. Amém."),
    ("Ave-Maria", "Ave Maria, cheia de graça, o Senhor é convosco; bendita sois vós entre as mulheres, "
     "e bendito é o fruto do vosso ventre, Jesus. Santa Maria, Mãe de Deus, rogai por nós, pecadores, "
     "agora e na hora de nossa morte. Amém."),
    ("Glória", "Glória ao Pai, ao Filho e ao Espírito Santo. Como era no princípio, agora e sempre. Amém."),
    ("Ó meu Jesus", "Ó meu Jesus, perdoai-nos, livrai-nos do fogo do inferno, levai as almas todas "
     "para o céu e socorrei principalmente as que mais precisarem."),
    ("Salve-Rainha", "Salve, Rainha, Mãe de misericórdia, vida, doçura e esperança nossa, salve! "
     "A vós bradamos, os degredados filhos de Eva. A vós suspiramos, gemendo e chorando neste vale de "
     "lágrimas. Eia, pois, advogada nossa, esses vossos olhos misericordiosos a nós volvei. E depois "
     "deste desterro, mostrai-nos Jesus, bendito fruto do vosso ventre. Ó clemente, ó piedosa, ó doce "
     "sempre Virgem Maria. Rogai por nós, santa Mãe de Deus, para que sejamos dignos das promessas de "
     "Cristo. Amém."),
]

# (número, dia da semana, tema, mistérios, introdução, [(título, referência, meditação)], pergunta)
DIAS = [
    (1, "segunda-feira", "dizer sim", "Mistérios Gozosos",
     "Hoje a gente começa pelo começo: um sim dito no silêncio de uma casa simples em Nazaré.",
     [("A Anunciação", "Lucas 1,26-38", "Maria não entende tudo, mas confia. Pense num sim que Deus está esperando de você, mesmo sem saber o resto do caminho."),
      ("A Visitação", "Lucas 1,39-56", "Grávida, Maria sai depressa para ajudar Isabel. A fé de verdade se levanta e vai até quem precisa."),
      ("O Nascimento de Jesus", "Lucas 2,1-20", "Deus escolhe nascer numa manjedoura, sem lugar na hospedaria. Ele cabe até nos cantos mais pobres da sua vida."),
      ("A Apresentação no Templo", "Lucas 2,22-38", "Maria e José entregam o filho a Deus. O que é mais precioso para você também pode ser oferecido a Ele."),
      ("Jesus encontrado no Templo", "Lucas 2,41-52", "Depois de três dias de angústia, eles o encontram na casa do Pai. Quando Deus parece longe, é lá que se procura.")],
     "Que sim eu estou adiando?"),
    (2, "terça-feira", "entregar o peso", "Mistérios Dolorosos",
     "Hoje a gente caminha com Jesus na Paixão e aprende com Ele o que fazer com o que pesa.",
     [("A agonia no Horto", "Lucas 22,39-46", "Jesus sente medo e não esconde isso do Pai. Você também pode rezar com sinceridade, do jeito que está."),
      ("A flagelação", "João 19,1", "Ele sofre em silêncio, sem devolver o mal. Pense numa ferida que você ainda carrega e entregue a Ele."),
      ("A coroação de espinhos", "Mateus 27,27-31", "Zombam dele como rei, e Ele continua amando. Peça força para não responder à humilhação com amargura."),
      ("Jesus carrega a cruz", "Lucas 23,26-32", "Simão de Cirene ajuda a carregar. Quem Deus colocou do seu lado para dividir o peso?"),
      ("A crucifixão e morte de Jesus", "Lucas 23,33-46", "Na cruz, Ele perdoa e se entrega: em tuas mãos entrego o meu espírito. Faça o mesmo com o que você não consegue resolver.")],
     "Que peso eu ainda não entreguei a Deus?"),
    (3, "quarta-feira", "esperança", "Mistérios Gloriosos",
     "Depois da cruz vem a manhã da Páscoa. Hoje a gente reza lembrando que a história não termina na dor.",
     [("A Ressurreição de Jesus", "Mateus 28,1-10", "As mulheres vão ao túmulo esperando um morto e encontram a vida. Deus ainda surpreende quem chega com o coração pesado."),
      ("A Ascensão de Jesus ao céu", "Atos 1,6-11", "Ele sobe, mas não abandona: deixa uma missão. Onde Deus está enviando você esta semana?"),
      ("A vinda do Espírito Santo", "Atos 2,1-13", "Os apóstolos, com medo e trancados, saem cheios de coragem. Peça o Espírito Santo para aquilo que te paralisa."),
      ("A Assunção de Maria ao céu", "", "A Igreja crê que Maria foi levada de corpo e alma para junto de Deus. É o destino que Ele prepara para cada um de nós."),
      ("A coroação de Maria, Rainha do céu e da terra", "Apocalipse 12,1", "A serva humilde de Nazaré é coroada. Em Deus, nenhuma fidelidade escondida fica sem recompensa.")],
     "Onde eu preciso voltar a ter esperança?"),
    (4, "quinta-feira", "Jesus no dia a dia", "Mistérios Luminosos",
     "Os mistérios da vida pública de Jesus, propostos por São João Paulo II em 2002. Hoje a gente olha "
     "para Jesus no meio das pessoas, em festas, estradas e mesas.",
     [("O Batismo no Jordão", "Mateus 3,13-17", "O Pai diz: este é o meu Filho amado. Pelo batismo, essa palavra também foi dita sobre você."),
      ("As bodas de Caná", "João 2,1-11", "Maria percebe que falta vinho e leva a necessidade a Jesus: fazei tudo o que Ele vos disser. Leve a Ele o que está faltando na sua casa."),
      ("O anúncio do Reino e o convite à conversão", "Marcos 1,14-15", "Jesus chama a mudar de vida. Que pequena mudança Ele te pede hoje?"),
      ("A Transfiguração", "Mateus 17,1-8", "No alto do monte, os discípulos veem a glória de Jesus antes da cruz. Guarde os momentos de luz para atravessar os dias difíceis."),
      ("A instituição da Eucaristia", "Lucas 22,14-20", "Na última ceia, Jesus se dá como alimento. Ele quer ficar com você todos os dias, não só aos domingos.")],
     "Onde Jesus está presente na minha rotina e eu não percebo?"),
    (5, "sexta-feira", "misericórdia", "Mistérios Dolorosos",
     "De novo, agora com outro olhar. Sexta-feira é o dia da Paixão, e hoje a gente olha para ela como o "
     "maior gesto de misericórdia da história. Se puder, reze às três da tarde, a hora em que Jesus morreu.",
     [("A agonia no Horto", "Mateus 26,36-46", "Os discípulos dormem, e Jesus não os condena: o espírito está pronto, mas a carne é fraca. Ele conhece as suas fraquezas e não desiste de você."),
      ("A flagelação", "Marcos 15,15", "Pilatos lava as mãos, e Jesus paga por uma culpa que não é dele. Agradeça o preço que Ele pagou por você."),
      ("A coroação de espinhos", "João 19,1-5", "Pilatos mostra Jesus ferido e diz: eis o homem. Peça olhos para ver Jesus em quem sofre perto de você."),
      ("Jesus carrega a cruz", "João 19,16-17", "Ele carrega uma cruz que era nossa. Quem precisa da sua paciência e do seu perdão esta semana?"),
      ("A crucifixão e morte de Jesus", "Lucas 23,33-43", "Pai, perdoa-lhes. E ao ladrão arrependido: hoje estarás comigo no paraíso. Nunca é tarde para pedir misericórdia.")],
     "A quem eu preciso perdoar, e a quem eu preciso pedir perdão?"),
    (6, "sábado", "família", "Mistérios Gozosos",
     "De novo, agora pelo olhar da Sagrada Família. O sábado é tradicionalmente dedicado a Nossa Senhora. "
     "Se der, reze este terço junto com alguém da sua casa.",
     [("A Anunciação", "Lucas 1,26-38", "A vida de uma família inteira muda com um sim. Reze pelos sins que sua família precisa dar."),
      ("A Visitação", "Lucas 1,39-56", "Duas primas se encontram, e a alegria transborda. Lembre de um parente que está longe e reze por ele agora."),
      ("O Nascimento de Jesus", "Lucas 2,1-20", "Não havia lugar para eles na hospedaria, e José cuida de Maria e do menino com o pouco que tem. Peça por quem luta para sustentar a própria casa."),
      ("A Apresentação no Templo", "Lucas 2,22-38", "Simeão e Ana, já idosos, reconhecem o Salvador. Reze pelos avós e pelos mais velhos da sua família."),
      ("Jesus encontrado no Templo", "Lucas 2,41-52", "Maria e José não entendem tudo o que o filho diz, mas continuam juntos. Peça paciência para os conflitos de casa.")],
     "Quem da minha família mais precisa da minha oração hoje?"),
    (7, "domingo", "gratidão", "Mistérios Gloriosos",
     "Domingo é o dia da Ressurreição, e hoje a semana termina agradecendo. Antes de cada dezena, "
     "lembre de uma graça que você recebeu nestes sete dias.",
     [("A Ressurreição de Jesus", "João 20,11-18", "Maria Madalena chora no túmulo, e Jesus a chama pelo nome. Ele também conhece o seu. Agradeça por ser chamado."),
      ("A Ascensão de Jesus ao céu", "Mateus 28,16-20", "Eu estou convosco todos os dias, até o fim do mundo. Agradeça pelos dias em que você sentiu essa presença."),
      ("A vinda do Espírito Santo", "Atos 2,1-13", "Cada um ouve na própria língua as maravilhas de Deus. Agradeça pelas pessoas que falaram de Deus para você."),
      ("A Assunção de Maria ao céu", "", "Proclamada como dogma em 1950, a Assunção mostra Maria vivendo plenamente em Deus. Agradeça por ter uma Mãe que reza por você."),
      ("A coroação de Maria", "Apocalipse 12,1", "Maria é Rainha porque serviu. Agradeça pelo bem que você conseguiu fazer nesta semana, mesmo pequeno.")],
     "Quais foram as três maiores graças desta semana?"),
]

DEPOIS = [
    "Se você chegou até aqui, rezou sete terços, ou 35 dezenas, em uma semana. Isso já é o começo de um hábito.",
    "Para continuar, o guia completo <b>30 Dias de Terço</b> leva você pelo mês inteiro, com meditações novas "
    "a cada dia, orações para intenções especiais e um diário de graças recebidas: "
    '<span class="placeholder">[link do ebook]</span>',
    "E todo domingo tem terço rezado no YouTube, no canal <b>Altar de Casa</b> (@altardecasa). "
    "Deixe sua intenção nos comentários do vídeo. A gente reza por ela.",
]
BENCAO = "Que Nossa Senhora acompanhe você nesta caminhada."
