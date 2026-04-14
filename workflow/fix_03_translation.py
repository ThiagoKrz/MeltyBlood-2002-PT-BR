#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Fix 03.TXT using binary-mode replacements to handle CRLF correctly.
"""

FILE = r"c:\Users\Thiago\Downloads\MeltyBlood+English Patch\MeltyBlood+English Patch\workflow\editavel_claude\texto_utf8\03.TXT"

with open(FILE, 'rb') as f:
    data = f.read()

def r(text):
    """Convert text with \n to bytes with \r\n"""
    return text.replace('\n', '\r\n').encode('utf-8')

replacements = []

# ------------------------------------------------------------------
# 1. Untranslated English block: Shiki/Sion patrol conversation
# ------------------------------------------------------------------
replacements.append((
    r('\u201cSo, you are different from the magi Senpai was\ntalking about?\u201d\\\n'),
    r('\u201cEntao voce e diferente dos magos que o\nSenpai mencionava?\u201d\\\n')
))

replacements.append((
    r('\u201cI am different from the majority of magi.\n There are factions of Magi Associations that\nguide the practice of rituals and the revelation\nof knowledge.\\\n\nMD 1\n Please think of alchemists as not practicing\nrituals, but discovering them.\u201d\\\n'),
    r('\u201cSou diferente da maioria dos magos.\n Existem fracoes das Associacoes de Magos que\nguiam a pratica de rituais e a revelacao\ndo conhecimento.\\\n\nMD 1\n Por favor, pense nos alquimistas nao como\npraticantes de rituais, mas descobridores deles.\u201d\\\n')
))

replacements.append((
    r('\u201cDiscover? You mean, like making new magic?\u201d\\\n'),
    r('\u201cDescobrir? Quer dizer, criar nova magia?\u201d\\\n')
))

replacements.append((
    r('\u201cMost types of magic are already identified, but\nwe discover new methods. As the name alchemist\nimplies, we try to create precious metals from\nbase metals, for example.\u201d\\\n'),
    r('\u201cA maioria dos tipos de magia ja foi identificada,\nmas descobrimos novos metodos. Como o nome\nalquimista indica, tentamos criar metais preciosos\na partir de metais basicos, por exemplo.\u201d\\\n')
))

replacements.append((
    r('\u201cAh, that makes sense now. Like... making gold out\nof lead?\u201d\\\n'),
    r('\u201cAh, faz sentido agora. Tipo...\ntransformar chumbo em ouro?\u201d\\\n')
))

replacements.append((
    r('\u201c...... Yes, but that refers to the Central\nAssociation of Alchemists. I am part of a\ndifferent organization of alchemists, the Atlas\nAcademy.\\\n\nMD 1\n We have no interest in the transmutation of\nelements.\u201d\\\n'),
    r('\u201c... Sim, mas isso se refere a Associacao Central\nde Alquimistas. Faco parte de uma organizacao\ndiferente de alquimistas, a Academia de Atlas.\\\n\nMD 1\n Nao temos interesse na transmutacao de elementos.\u201d\\\n')
))

replacements.append((
    r('\u201cI see. So there\u2019s even different kinds of\nalchemists.\u201d\\\n'),
    r('\u201cEntendo. Entao existem ate tipos\ndiferentes de alquimistas.\u201d\\\n')
))

replacements.append((
    r('\u201cNot kinds, but factions. We are considered\nsomewhat heretics. Among the three main branches\nof the Magi Associations, Atlas is considered\nsomewhat of a tumor.\u201d\\\n'),
    r('\u201cNao tipos, mas fracoes. Somos considerados\numa especie de hereges. Entre os tres ramos\nprincipais das Associacoes de Magos, Atlas e\nconsiderada uma especie de tumor.\u201d\\\n')
))

replacements.append((
    r('\u201cAh, that word again. Is Atlas a place?\u201d\\\n'),
    r('\u201cAh, essa palavra de novo. Atlas e um lugar?\u201d\\\n')
))

replacements.append((
    r('\u201cA place? Yes. There is an association based on an\nacademy located in the Atlas mountains...... The\nmagi of London call it The Pit.\\\n\nMD 1\n Well, it is surrounded only by desert, so it may\nnot be too inaccurate.\u201d\\\n'),
    r('\u201cUm lugar? Sim. Ha uma associacao baseada numa\nacademia localizada nas montanhas de Atlas...\nOs magos de Londres a chamam de O Poco.\\\n\nMD 1\n Bom, e cercada apenas por deserto, entao\nnao e muito impreciso.\u201d\\\n')
))

replacements.append((
    r('\u201cDesert......? Then, where are you from?\u201d\\\n'),
    r('\u201cDeserto...? Entao, de onde voce vem?\u201d\\\n')
))

replacements.append((
    r('\u201cIt is said to be a land where much magic\noriginates. But simply, it is a place with a lot\nof history.\u201d\\\n'),
    r('\u201cDizem ser uma terra onde muita magia tem origem.\nMas simplesmente, e um lugar com muita historia.\u201d\\\n')
))

replacements.append((
    r(' We speak of these mysterious and complicated\nthings as we patrol.\\\n'),
    r(' Conversamos sobre essas coisas misteriosas\ne complicadas enquanto patrulhamos.\\\n')
))

replacements.append((
    r(' She isn\u2019t wordy, but she isn\u2019t close-mouthed,\neither. In fact, she answers most of my questions\nand asks me some in turn.\\\n'),
    r(' Ela nao e tagarela, mas tambem nao e fechada.\n Na verdade, responde quase todas as minhas\nperguntas e me faz algumas tambem.\\\n')
))

replacements.append((
    r(' She doesn\u2019t start any unnecessary conversation,\nbut if it is necessary, she goes really deep in\ndetail.\\\n'),
    r(' Ela nao comeca conversas desnecessarias,\nmas quando e necessario, vai bem fundo\nnos detalhes.\\\n')
))

replacements.append((
    r('\u201c...... (I think this girl just loves to\ntalk)......\u201d\\\n'),
    r('\u201c...... (Acho que essa garota simplesmente\ngosta de conversar)......\u201d\\\n')
))

replacements.append((
    r('\u201cDo you have any other questions?\u201d\\\n'),
    r('\u201cTem mais alguma pergunta?\u201d\\\n')
))

replacements.append((
    r('\u201cOh, uh...... I was just wondering what kind of\nstudying your alchemy involves.\u201d\\\n'),
    r('\u201cAh, bom...... estava me perguntando que tipo\nde estudo sua alquimia envolve.\u201d\\\n')
))

replacements.append((
    r('\u201cHuman research. You could say it is more science\nthan alchemy.\u201d\\\n'),
    r('\u201cPesquisa humana. Poderia dizer que e mais\nciencia do que alquimia.\u201d\\\n')
))

replacements.append((
    r('\u201cHuman research? You mean, not magic or sorcery?\u201d\n \\\n'),
    r('\u201cPesquisa humana? Quer dizer, nao magia ou feiticaria?\u201d\n \\\n')
))

replacements.append((
    r('\u201cYes. The alchemists of Atlas were originally a\ngathering of those with little magical ability due\nto having a small number of Magic Circuits.\\\n\nMD 1\n They decided for themselves to take a completely\nnatural approach and proceed forward as humans to\nachieve their goals.\\\n\nMD 1\n The result of that is the present Atlas Academy.\n We use above all else our own intellect to make a\nblueprint for the future.\u201d\\\n'),
    r('\u201cSim. Os alquimistas de Atlas eram originalmente\num grupo com pouca habilidade magica, por terem\npoucos Circuitos Magicos.\\\n\nMD 1\n Por conta propria, decidiram seguir uma abordagem\ncompletamente natural e avancarem como humanos\npara alcancar seus objetivos.\\\n\nMD 1\n O resultado disso e a atual Academia de Atlas.\n Usamos acima de tudo nossa propria inteligencia\npara criar um projeto do futuro.\u201d\\\n')
))

replacements.append((
    r('\u201cMake\u2500\u2500\u2500the future?\u201d\\\n'),
    r('\u201cCriar\u2500\u2500\u2500o futuro?\u201d\\\n')
))

replacements.append((
    r('\u201cIt goes without saying that the future is not\nsomething that occurs, but is something that is\nmade.\\\n\nMD 1\n With the ingredients of the present day, we make\nthe future for better or worse. We analyze these\ningredients to measure the future.\\\n\nMD 1\n We dramatically shift probability to make a\nperfect model from the ingredients.\\\n\nMD 1\n Magic Circuits are paths connecting to the \u2018root\u2019\ncalled \u2018The One\u2019. Magi use these to bring their\nideal future closer.\\\n\nMD 1\n However, those of us with meager Magic Circuits\nmust rely only upon our own intellect to make that\nideal future.\u201d\\\n'),
    r('\u201cE obvio que o futuro nao e algo que acontece,\nmas algo que e criado.\\\n\nMD 1\n Com os ingredientes do presente, criamos o futuro\npara melhor ou pior. Analisamos esses ingredientes\npara medir o futuro.\\\n\nMD 1\n Alteramos dramaticamente a probabilidade para\ncriar um modelo perfeito a partir dos ingredientes.\\\n\nMD 1\n Circuitos Magicos sao caminhos conectados a\n\u2018raiz\u2019 chamada \u2018O Um\u2019. Magos os usam para\naproximar seu futuro ideal.\\\n\nMD 1\n Porem, nos com poucos Circuitos Magicos precisamos\nconfiar apenas na nossa propria inteligencia\npara criar esse futuro ideal.\u201d\\\n')
))

replacements.append((
    r('\u201cTo make an ideal future......? That means those\nof the past, they......\u201d\\\n'),
    r('\u201cPara criar um futuro ideal...? Isso significa\nque os do passado, eles...\u201d\\\n')
))

# ------------------------------------------------------------------
# 2. Remaining English: Sion monologue about Atlas (pinnacle etc)
# ------------------------------------------------------------------
replacements.append((
    r(' The pinnacle of alchemy is creating a miracle.\n That is the magic of alchemy.\\\n\nMD 2 1\n We are weak.\n Our bodies are hereditarily frail and our Magic\nCircuits are below average.\\\n\nMD 2\n The source of alchemy as derived by our ancestors\nis different from what we practice.\\\n\nMD 2\n Seeking to avoid the final end, we created\nvarious weapons. However, the truth is, all we do\nnow is make weapons to protect ourselves.\\\n\nMD 2\n Not for results; just to make weapons.\\\n\nMD 2\n Consequently, our Academy has only one rule.\n\u201cNothing is forbidden except the release of\ncreation secrets.\u201d\\\n\nMD 2\n Do not associate with Atlas.\n That was the line from the Central Association.\n Before we knew it, we were treated as a tolerated\ncancer.\\\n\nMD 2\n We do nothing.\n We are the magi who descend into the pit solely\nto create phenomenal weapons.\\\n\nMD 2\n Our exposure would be nothing less than tearing\nopen the seal on every weapon we created and\nunleashing their destructive force on an\nunsuspecting world.\\\n'),
    r(' O auge da alquimia e criar um milagre.\n Essa e a magia da alquimia.\\\n\nMD 2 1\n Somos fracos.\n Nossos corpos sao hereditariamente frageis\ne nossos Circuitos Magicos estao abaixo da media.\\\n\nMD 2\n A fonte da alquimia derivada de nossos\nancestris e diferente do que praticamos.\\\n\nMD 2\n Buscando evitar o fim ultimo, criamos diversas\narmas. No entanto, a verdade e que tudo o que\nfazemos agora e criar armas para nos proteger.\\\n\nMD 2\n Nao por resultados, mas apenas para criar armas.\\\n\nMD 2\n Consequentemente, nossa Academia tem apenas uma regra.\n\u201cNada e proibido, exceto a divulgacao\ndos segredos de criacao.\u201d\\\n\nMD 2\n Nao se associe a Atlas.\n Essa foi a determinacao da Associacao Central.\n Antes que percebessemos, eramos tratados\ncomo um cancer tolerado.\\\n\nMD 2\n Nao fazemos nada.\n Somos os magos que descem ao poco unicamente\npara criar armas fenomenais.\\\n\nMD 2\n Nossa exposicao nao seria nada menos\ndo que rasgar o selo de cada arma que criamos\ne desencadear sua forca destrutiva\nnum mundo despreparado.\\\n')
))

# ------------------------------------------------------------------
# 3. Fix garbled name section
# ------------------------------------------------------------------
replacements.append((
    r(' E dai se tira as causas diretas sobre\n o que cunhou nossos prenomes \u00e0 rua.\n \u2500\u2500\u2500Os tais alquimistas sombrios de Atlas.\n Uma alus\u00e3o exata das forcas imensas como O Gigante \nque susteve pro eterno o ceu enorme sob bracos seus em silecio.\\\n'),
    r(' Por isso recebemos nosso nome.\n \u2500\u2500\u2500Os alquimistas de Atlas.\n O nome do gigante que silenciosamente\nsustentava os ceus.\\\n')
))

# ------------------------------------------------------------------
# 4. Fix garbled "fitting name" passage
# ------------------------------------------------------------------
replacements.append((
    r('\u201c... Um nome deveras ajustado \nna pecha que caiu pros coitados eremitas \ndo instituto de Atlas.\u201d\\\n\nFS 2 0\nMD 2\n \u2500\u2500\u2500Mas  a parte o tom acido que salta aos labios \nnem \u00e9 de causar um espanto ter\ndesilusao em seculos nas almas mais tenras \n  Mas, na idade certa ainda abrigara \ntal desvario romantizado que se apaga \nsem dor.\n No meu futuro oco, nao prevejo chance alguma   \nde ve-los no clar\u00e3o final a mim... mas... agora...  \\\n'),
    r('\u201c... Um nome apropriado para os alquimistas\nreclursos e isolados da Academia de Atlas.\u201d\\\n\nFS 2 0\nMD 2\n \u2500\u2500\u2500Nao e de surpreender se sentir assim.\n Ainda sou jovem, entao ainda tenho sonhos.\n Com o passar dos anos, nao serei mais capaz\nde ve-los.\\\n')
))

# ------------------------------------------------------------------
# 5. Fix garbled nightfall/partner passage
# ------------------------------------------------------------------
replacements.append((
    r('\u201c... Ainda temos bastante e solto do tempo antes  que caia\na total noite escura. Sera prudente investir mais na rotina  de patrulhas.\u201d\\\n\nFS 2 0\nMD 2\n Shiki presta maos  \u00e0  mim no fim ultimo pra eu\nenquadrar meus percalcos , pois entao nao \u00e9 nada  em via \ndesviante dar e render os meritos   aos exames\n e encontrar tal  vampiro por sua busca e conta. \n Afinal  de caso e efeito, ele virou meu\u2500\u2500\u2500\\\n\nFC 2 0 9\nFS 2 1\nMD 2\n\u201cMeu companheiro de lutas .\u201d\\\n'),
    r('\u201c... Ainda ha tempo antes do anoitecer.\nTalvez eu devesse coletar algumas informacoes.\u201d\\\n\nFS 2 0\nMD 2\n Shiki esta me ajudando a alcancar meu objetivo,\nentao eu tambem deveria ajuda-lo a encontrar\nos vampiros.\n Afinal, ele e o meu\u2500\u2500\u2500\\\n\nFC 2 0 9\nFS 2 1\nMD 2\n\u201cMeu parceiro.\u201d\\\n')
))

# ------------------------------------------------------------------
# 6. Fix garbled same-age passage
# ------------------------------------------------------------------
replacements.append((
    r(' Alias, sem contar que e provavel \n de se colocar na faixa real \nao meu padrao de idades. Eu s\u00f3 o achava incomum ao\ntatear que nao sabia por si no que ele andava\ntendo como referencia garotos e jovens. Nunca havia ate\nt\u00ea-lo na frente de meus olhos vislumbrado, isso la \nna cova sem fim que cresci, entao... \u00e9 diferente de ser normal \ntal ato em vista.\n\n   Entao \u00e9 bem simples o que digo : sequer passava em mim  ser   e como \nera de estar nas vias de um que vivesse na faixa . E  so o ser, homem o bastante ao obvio  mas  \nnum ponto fora pra  distante das bordas de minhas   redomas.\\\n'),
    r(' Alem disso, ele provavelmente tem a mesma faixa\netaria que eu. Era estranho para mim imaginar\nalguem da minha idade antes de sair dali.\n Em outras palavras, nunca soube o que era\nestar com alguem da minha faixa etaria.\n Por ser do sexo oposto, e ainda mais alem\nda minha compreensao.\\\n')
))

# ------------------------------------------------------------------
# 7. Fix garbled data/betray passage
# ------------------------------------------------------------------
replacements.append((
    r('\u201c... Hm. Coletei todas as fontes sobre o Shiki em\nbanco de dados . Ele \nnao guarda tra\u00e7os mais e n\u00e3o foge\ndo entendimento. Na conta das margens \u00e9 vis\u00edvel isso  \u201d\\\n\nFS 2 0\nMD 2\n Pela logica de sua leitura  \u00e9 que o \nuso \u00e0 bem crer que me preste e \najude.\\\n\nMD 2\n Os  tais tracos pra formar    \n  \u201cfazer trai\u00e7\u00e3o ou revirar pra quebra\u201d  ,   nao tem espaco    no sistema de\n   agir da conta operacional interna.\nMesmo nao o selando como a ser feito sem nada em escrito  \n  nada tem com os termos que o mudaria em me machucar as  \\\n'),
    r('\u201c... Hm. Ja coletei dados suficientes sobre o Shiki.\nNao ha nada que nao entendo sobre ele.\u201d\\\n\nFS 2 0\nMD 2\n Portanto, posso confiar que ele esta me ajudando.\\\n\nMD 2\n O comando \u2018trair\u2019 nao esta sequer presente\nna sua logica operacional, entao mesmo sem\num contrato, ele nao poderia me trair.\\\n')
))

# ------------------------------------------------------------------
# 8. Fix garbled "match efforts" passage
# ------------------------------------------------------------------
replacements.append((
    r('\u201c\u2500\u2500\u2500Entao, nessa via , que eu sinta dever de nivelar   e igualar  \n  e dar as prestacoes justas a  medida . Nem \n  que so em algo raso aos meus olhos \u201d\\\n\nFS 2 0\nMD 2\n E ergo  ao chao dos pes minhas desculpas pra mim mesma \nao mesmo ato. \\\n\nMD 2\n ...... E a visao choca.  N\u00e3o  \n  me \u00e9 dado como ter sido senao \n a primeira vez numa via e inteira  me dar tais fatos?\u2500\u2500\u2500\u2500\\\n'),
    r('\u201c\u2500\u2500\u2500E por isso que preciso corresponder\naos seus esforcos, pelo menos um pouco.\u201d\\\n\nFS 2 0\nMD 2\n Levanto enquanto falo essa desculpa para mim mesma.\\\n\nMD 2\n ...... E entao me ocorre.\n Sera que esta nao e a primeira vez que\npreciso dar uma desculpa?\u2500\u2500\u2500\u2500\\\n')
))

# Apply all replacements
count = 0
for old, new in replacements:
    if old in data:
        data = data.replace(old, new)
        count += 1
    else:
        print(f"WARNING: Could not find pattern starting with: {old[:50]}")

print(f"Applied {count}/{len(replacements)} replacements")

with open(FILE, 'wb') as f:
    f.write(data)

print("File saved.")
