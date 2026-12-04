# -*- coding: utf-8 -*-
"""
Contenu des articles « Inspirations ».
Pour ajouter un article : copier un bloc, changer le slug (URL), puis lancer
    python3 tools/generer-articles.py
Chaque article est une vraie page HTML indexable par Google.
Les "sections" sont des couples (sous-titre H2, [paragraphes]).
"""

ARTICLES = [
    {
        "slug": "la-vie-na-pas-de-replay",
        "date": "2026-11-21",
        "cat": "Parentalité",
        "cover": "pink",
        "cover_text": "La vie n'a pas de replay.",
        "title": "La vie n'a pas de replay : arrêter de subir le rythme du quotidien",
        "seo_title": "La vie n'a pas de replay : parent, arrêter de subir",
        "description": "Activités, courses, « il faut »… Quand on est parent, on court sans cesse. Comment vivre son quotidien plutôt que le subir ? Conseils de coach.",
        "excerpt": "Entre les activités, les courses et les « il faut », on finit par subir le rythme… et oublier pourquoi on fait tout ça.",
        "intro": "J'ai lu il y a quelques jours cette phrase : « La vie n'a pas de replay. » Et je la trouve tellement juste. Nous sommes souvent pris dans le tourbillon du quotidien : le temps qui passe, les choses à faire, les « il faut »…",
        "sections": [
            ("Quand on est parent, on court tout le temps", [
                "Le samedi devient une course d'obstacles entre les activités des enfants, les courses, le ménage, les invitations. « Le samedi, c'est l'enfer ! » : combien de fois l'ai-je pensé ou entendu ?",
                "On finit par subir le rythme. Et parfois, on en oublie presque pourquoi on a fait des enfants : pour la joie, l'amour, la tendresse, l'émerveillement.",
            ]),
            ("Changer de regard sur les moments du quotidien", [
                "Cela ne veut pas dire que tout est facile ni que la fatigue n'existe pas. La charge mentale est bien réelle. Mais on peut apprendre à regarder autrement ces moments : ne pas voir uniquement ce qu'il y a à faire, mais aussi tout ce qu'il y a à vivre.",
                "Organiser l'anniversaire de son enfant peut être une longue liste de tâches : planifier, envoyer les messages, faire les courses, chercher des idées… ou devenir un souvenir que l'on savoure pleinement, avec lui.",
            ]),
            ("Trois questions pour reprendre la main", [
                "Qu'est-ce qui, dans ma semaine, est vraiment indispensable ? Qu'est-ce que je pourrais déléguer, simplifier ou partager avec les enfants ? Et quel moment pourrais-je décider de vivre pleinement, sans téléphone ni liste dans la tête ?",
                "En coaching parental, c'est souvent par ces petites prises de conscience que tout commence à bouger.",
            ]),
        ],
        "question": "Et vous, quel moment de votre semaine pourriez-vous vivre plutôt que subir ?",
    },
    {
        "slug": "famille-pas-un-hotel-faire-participer-les-enfants",
        "date": "2026-11-10",
        "cat": "Famille 2.0",
        "cover": "teal",
        "cover_text": "« Nous ne sommes pas un hôtel all-inclusive ! »",
        "title": "On n'est pas à l'hôtel : faire participer les enfants à la vie de famille",
        "seo_title": "Faire participer les enfants aux tâches ménagères",
        "description": "Comment faire participer les enfants à la vie de famille sans crier ? Parfois, changer quelques mots suffit. L'intelligence familiale expliquée.",
        "excerpt": "Parfois, changer quelques mots suffit à changer toute une dynamique familiale.",
        "intro": "Une petite anecdote familiale qui illustre quelque chose d'important : parfois, il suffit de changer quelques mots pour changer toute une dynamique.",
        "sections": [
            ("Une nuance qui change tout", [
                "« Les enfants, venez mettre le couvert ! » ou « Les enfants, à table, le repas est prêt ! » : vous voyez la nuance ?",
                "Dans le second cas, tout est déjà fait. Chacun arrive et s'installe, comme au restaurant. Dans le premier, le repas est prêt, tout le monde est invité… mais il reste une petite mission à accomplir ensemble.",
            ]),
            ("Une famille, ce n'est pas un hôtel all-inclusive", [
                "Chacun participe à la vie collective, à sa manière et selon son âge. Et on peut commencer tôt : un enfant de 3 ans peut poser les serviettes, un enfant de 7 ans mettre la table entière.",
                "Mettre le couvert, c'est aussi l'occasion de se retrouver, de raconter sa journée, de partager un moment ensemble.",
            ]),
            ("Moins de charge mentale, plus de lien", [
                "Moins de charge pour les parents, plus de participation pour les enfants, et du temps de qualité en famille. C'est ça aussi, l'intelligence familiale : apprendre à faire ensemble plutôt que de tout faire à la place des autres.",
            ]),
        ],
        "question": "Chez vous, qui met le couvert ?",
    },
    {
        "slug": "hypersensibilite-une-richesse",
        "date": "2026-10-20",
        "cat": "Hypersensibilité",
        "cover": "cream",
        "cover_text": "Vous ressentez tout… parfois trop ?",
        "title": "Hypersensibilité : ressentir intensément, c'est aussi une richesse",
        "seo_title": "Hypersensibilité adulte : une vraie richesse",
        "description": "Émotions intenses, empathie, cerveau en ébullition : l'hypersensibilité n'est pas un défaut. Comment mieux se connaître et se ressourcer ?",
        "excerpt": "Émotions intenses, cerveau en ébullition… Et si ces particularités devenaient des forces ?",
        "intro": "Ces derniers temps, j'ai beaucoup échangé autour de l'atypie, de l'hypersensibilité et de cette façon si particulière de ressentir le monde. Un sujet qui me touche profondément, parce qu'avant d'en parler en tant que coach, c'est avant tout ce que je suis.",
        "sections": [
            ("Hypersensible : de quoi parle-t-on ?", [
                "Des émotions intenses, une grande sensibilité à celles des autres, un cerveau parfois en ébullition, une fatigue qui arrive vite dans le bruit ou la foule… Je connais bien tout ça.",
                "On parle souvent de ces particularités comme de difficultés à gérer. On entend « tu es trop sensible », « tu en fais trop ». Pourtant, elles peuvent devenir de formidables richesses : empathie, intuition, créativité, capacité à percevoir ce que d'autres ne voient pas.",
            ]),
            ("Apprendre à se connaître pour ne plus s'épuiser", [
                "La clé, c'est de se connaître, de respecter son fonctionnement et d'écouter ses besoins avant d'arriver au point de bascule.",
                "Cela passe par repérer ses signaux d'alerte, comprendre ce qui nous recharge et ce qui nous vide, et s'autoriser à se ressourcer sans culpabiliser.",
            ]),
            ("Trouver ce qui vous ressource, vous", [
                "Pour moi, c'est la nature : la brume qui se lève, le soleil qui apparaît, le calme. Pour vous, ce sera peut-être la musique, le sport, la solitude ou au contraire un moment avec un proche.",
                "C'est exactement ce que nous travaillons dans le coaching des profils atypiques.",
            ]),
        ],
        "question": "Qu'est-ce qui vous aide, vous, à retrouver votre énergie ?",
    },
    {
        "slug": "courbe-du-changement",
        "date": "2026-10-03",
        "cat": "Coaching",
        "cover": "teal",
        "cover_text": "Point A → Point B",
        "title": "La courbe du changement : pourquoi changer n'est jamais linéaire",
        "seo_title": "La courbe du changement : les étapes pour avancer",
        "description": "Doutes, retours en arrière, perte de confiance : le changement est rarement linéaire. Comprendre sa courbe pour ne plus vivre ces étapes comme des échecs.",
        "excerpt": "Objectif, motivation, action… puis les doutes et les retours en arrière. C'est normal.",
        "intro": "Quand on décide de changer quelque chose dans sa vie, on imagine souvent que tout va s'enchaîner naturellement. On se fixe un objectif. On se motive. On passe à l'action.",
        "sections": [
            ("Et puis… les doutes arrivent", [
                "Il y a les imprévus, les retours en arrière, les moments où l'on perd confiance ou où l'on ne sait plus vraiment comment avancer.",
                "C'est normal. Le changement est rarement linéaire, et ces passages ne sont pas des échecs : ce sont des étapes.",
            ]),
            ("Les étapes de la courbe du changement", [
                "La courbe du changement décrit ce que l'on traverse : l'élan du départ, la résistance, le creux du doute, puis l'expérimentation et enfin l'intégration du nouveau fonctionnement.",
                "La connaître permet de se dire, au cœur du creux : « Je suis exactement là où il est normal d'être. » Et de continuer.",
            ]),
            ("Du point A au point B, avec un coach", [
                "En coaching, je vous accompagne à clarifier ce que vous voulez vraiment, comprendre ce qui vous freine et trouver vos propres ressources pour avancer vers votre point B.",
            ]),
        ],
        "question": "Vous sentez que quelque chose doit bouger, sans savoir par où commencer ?",
    },
    {
        "slug": "ralentir-sans-culpabiliser",
        "date": "2026-09-14",
        "cat": "Bien-être",
        "cover": "pink",
        "cover_text": "S'autoriser à ralentir",
        "title": "S'autoriser à ralentir, sans culpabiliser",
        "seo_title": "Ralentir sans culpabiliser quand on est parent",
        "description": "On sait prendre soin des autres, mais pour soi il faudrait une bonne raison. Pourquoi s'autoriser à ralentir est essentiel, pour vous et pour vos enfants.",
        "excerpt": "On sait prendre soin des autres… mais pour soi, il faudrait presque une bonne raison.",
        "intro": "Nous sommes nombreux à savoir prendre soin des autres, gérer, anticiper, organiser, avancer… Mais lorsqu'il s'agit de nous, il faudrait presque avoir une bonne raison.",
        "sections": [
            ("Les petites phrases qui nous empêchent de souffler", [
                "Prendre du temps pour soi ? « Je n'ai pas le temps. » Ne rien faire ? « Je devrais plutôt faire quelque chose d'utile. » Souffler ? « J'ai encore tellement de choses à faire… »",
                "Arrêtons de culpabiliser de prendre soin de nous.",
            ]),
            ("Ce que nous transmettons à nos enfants", [
                "Un parent épuisé, qui fonctionne constamment en mode « faire », transmet malgré lui cette idée à ses enfants : pour avoir de la valeur, il faut être dans l'action.",
                "L'intelligence familiale, c'est aussi créer un autre modèle : un modèle où l'on peut ralentir, respirer, être présent, profiter d'un arbre, du ciel, du vent… sans rien avoir à rentabiliser.",
            ]),
            ("Commencer petit : 15 minutes", [
                "Quinze minutes de marche un soir de semaine peuvent suffire à couper avec sa journée et retrouver sa famille autrement : plus disponible, plus présent, plus serein.",
                "Et surveillez votre « voyant d'énergie » : vert, orange ou rouge ? Inutile d'attendre d'être complètement à sec pour faire le plein.",
            ]),
        ],
        "question": "Qu'est-ce que vous pourriez vous autoriser aujourd'hui, sans culpabiliser ?",
    },
    {
        "slug": "dire-non-a-son-enfant-communication-non-violente",
        "date": "2026-07-18",
        "cat": "Communication NonViolente",
        "cover": "cream",
        "cover_text": "Dire non, c'est aussi aimer.",
        "title": "Dire « non » à son enfant ne fait pas de vous un mauvais parent",
        "seo_title": "Dire non à son enfant avec la CNV",
        "description": "La CNV, ce n'est pas ne jamais se fâcher. Comment poser des limites à son enfant avec fermeté, douceur et respect, avant l'explosion ?",
        "excerpt": "La CNV, ce n'est pas ne jamais se mettre en colère : c'est écouter ses besoins avant que la cocotte-minute n'explose.",
        "intro": "Et si la Famille 2.0 n'était pas une famille parfaite, mais une famille qui choisit d'évoluer ? Une famille qui vous ressemble ?",
        "sections": [
            ("La CNV n'interdit pas la colère", [
                "La Communication NonViolente ne consiste pas à ne jamais se mettre en colère. Elle nous invite à écouter nos besoins avant que la cocotte-minute n'explose, afin de poser des limites avec fermeté, douceur et respect.",
            ]),
            ("Dire non, c'est donner une place à chacun", [
                "Dire « non » à son enfant ne fait pas de nous un mauvais parent. Au contraire : c'est lui montrer que chacun a sa place dans la famille, avec ses émotions, ses besoins et ses limites.",
                "Un « non » posé tôt, calmement, en exprimant ce que l'on ressent et ce dont on a besoin, est souvent bien mieux reçu qu'un « non » qui éclate après avoir trop pris sur soi.",
            ]),
            ("Créer votre Famille 2.0", [
                "La Famille 2.0, c'est créer une nouvelle version de sa famille, à son image. Une famille où l'on ne reproduit pas automatiquement les schémas du passé, mais où l'on construit chaque jour des relations plus conscientes, plus apaisées et plus alignées avec ses valeurs.",
                "Il n'est jamais trop tard pour réinventer sa façon d'être en famille.",
            ]),
        ],
        "question": "Attendez-vous parfois d'être à bout avant d'oser dire non ?",
    },
]
