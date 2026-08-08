from flask import Flask, render_template, abort

app = Flask(__name__)

receitas = [
    {
        "id": 1,
        "nome": "Lasanha à Bolonhesa",
        "imagem": "https://images.unsplash.com/photo-1574894709920-11b28e7367e3?auto=format&fit=crop&w=900&q=80",
        "tempo": "60 min",
        "descricao": "Uma clássica lasanha italiana com molho de carne, queijo e camadas de massa.",
        "ingredientes": [
            "500 g de carne moída",
            "500 g de massa para lasanha",
            "400 g de molho de tomate",
            "300 g de muçarela",
            "200 g de presunto",
            "1 cebola picada",
            "2 dentes de alho",
            "Sal e pimenta a gosto",
            "Azeite"
        ],
        "preparo": [
            "Refogue a cebola e o alho no azeite.",
            "Adicione a carne moída e cozinhe até dourar.",
            "Acrescente o molho de tomate, sal e pimenta e cozinhe por 15 minutos.",
            "Monte a lasanha alternando massa, molho, presunto e queijo.",
            "Finalize com muçarela e leve ao forno preaquecido a 180 °C por aproximadamente 35 minutos."
        ]
    },
    {
        "id": 2,
        "nome": "Risoto de Cogumelos",
        "imagem": "https://images.unsplash.com/photo-1476124369491-e7addf5db371?auto=format&fit=crop&w=900&q=80",
        "tempo": "35 min",
        "descricao": "Risoto cremoso de cogumelos, perfeito para um almoço ou jantar especial.",
        "ingredientes": [
            "1 xícara de arroz arbóreo",
            "200 g de cogumelos fatiados",
            "1/2 cebola picada",
            "1 litro de caldo de legumes",
            "1/2 xícara de vinho branco",
            "50 g de parmesão ralado",
            "2 colheres de manteiga",
            "Sal e pimenta a gosto"
        ],
        "preparo": [
            "Refogue a cebola em uma colher de manteiga.",
            "Adicione o arroz e mexa por alguns minutos.",
            "Coloque o vinho branco e espere evaporar.",
            "Adicione o caldo de legumes aos poucos, mexendo sempre.",
            "Quando o arroz estiver quase pronto, acrescente os cogumelos.",
            "Finalize com manteiga e parmesão e sirva imediatamente."
        ]
    },
    {
        "id": 3,
        "nome": "Frango ao Curry",
        "imagem": "https://images.unsplash.com/photo-1603894584373-5ac82b2ae398?auto=format&fit=crop&w=900&q=80",
        "tempo": "40 min",
        "descricao": "Frango suculento preparado com curry, leite de coco e temperos aromáticos.",
        "ingredientes": [
            "500 g de peito de frango em cubos",
            "1 cebola picada",
            "2 dentes de alho",
            "2 colheres de curry",
            "200 ml de leite de coco",
            "1 tomate picado",
            "1 colher de azeite",
            "Sal a gosto",
            "Coentro ou salsinha"
        ],
        "preparo": [
            "Tempere o frango com sal e curry.",
            "Aqueça o azeite e doure o frango.",
            "Adicione a cebola, o alho e o tomate.",
            "Acrescente o leite de coco e misture.",
            "Cozinhe em fogo baixo por cerca de 20 minutos.",
            "Finalize com coentro ou salsinha e sirva."
        ]
    },
    {
        "id": 4,
        "nome": "Panquecas Americanas",
        "imagem": "https://images.unsplash.com/photo-1528207776546-365bb710ee93?auto=format&fit=crop&w=900&q=80",
        "tempo": "20 min",
        "descricao": "Panquecas fofinhas e douradas para começar o dia com muito sabor.",
        "ingredientes": [
            "1 xícara de farinha de trigo",
            "1 colher de açúcar",
            "1 colher de fermento",
            "1 ovo",
            "3/4 de xícara de leite",
            "2 colheres de manteiga derretida",
            "Uma pitada de sal",
            "Mel ou frutas para servir"
        ],
        "preparo": [
            "Misture a farinha, o açúcar, o fermento e o sal.",
            "Em outro recipiente, misture o ovo, leite e manteiga.",
            "Junte os ingredientes líquidos aos secos.",
            "Misture delicadamente até formar uma massa homogênea.",
            "Coloque pequenas porções em uma frigideira untada.",
            "Doure dos dois lados e sirva com mel ou frutas."
        ]
    },
    {
        "id": 5,
        "nome": "Hambúrguer Artesanal",
        "imagem": "https://images.unsplash.com/photo-1568901346375-23c9450c58cd?auto=format&fit=crop&w=900&q=80",
        "tempo": "30 min",
        "descricao": "Hambúrguer artesanal suculento com queijo, salada e molho especial.",
        "ingredientes": [
            "500 g de carne moída",
            "4 pães de hambúrguer",
            "4 fatias de queijo",
            "1 tomate",
            "Folhas de alface",
            "1 cebola",
            "Maionese",
            "Sal e pimenta a gosto"
        ],
        "preparo": [
            "Divida a carne em quatro porções e modele os hambúrgueres.",
            "Tempere com sal e pimenta.",
            "Grelhe os hambúrgueres em uma frigideira bem quente.",
            "Coloque uma fatia de queijo sobre cada hambúrguer.",
            "Monte os sanduíches com pão, maionese, alface, tomate, carne e cebola.",
            "Sirva imediatamente."
        ]
    },
    {
        "id": 6,
        "nome": "Tacos Mexicanos",
        "imagem": "https://images.unsplash.com/photo-1551504734-5ee1c4a1479b?auto=format&fit=crop&w=900&q=80",
        "tempo": "30 min",
        "descricao": "Tacos crocantes recheados com carne temperada, vegetais e queijo.",
        "ingredientes": [
            "8 tortillas de milho",
            "400 g de carne moída",
            "1 cebola picada",
            "1 tomate picado",
            "100 g de queijo ralado",
            "Alface picada",
            "1 colher de páprica",
            "1 colher de cominho",
            "Sal a gosto"
        ],
        "preparo": [
            "Refogue a cebola e acrescente a carne moída.",
            "Tempere com páprica, cominho e sal.",
            "Cozinhe até a carne ficar bem dourada.",
            "Aqueça as tortillas rapidamente em uma frigideira.",
            "Recheie com carne, alface, tomate e queijo.",
            "Dobre as tortillas e sirva."
        ]
    },
    {
        "id": 7,
        "nome": "Brownie de Chocolate",
        "imagem": "https://images.unsplash.com/photo-1564355808539-22fda35bed7e?auto=format&fit=crop&w=900&q=80",
        "tempo": "45 min",
        "descricao": "Brownie intenso de chocolate, com interior macio e uma deliciosa crosta.",
        "ingredientes": [
            "200 g de chocolate meio amargo",
            "150 g de manteiga",
            "1 xícara de açúcar",
            "3 ovos",
            "1 xícara de farinha de trigo",
            "1/2 xícara de cacau em pó",
            "1 colher de chá de essência de baunilha",
            "Uma pitada de sal"
        ],
        "preparo": [
            "Derreta o chocolate junto com a manteiga.",
            "Misture o açúcar e os ovos.",
            "Adicione o chocolate derretido e a baunilha.",
            "Acrescente a farinha, o cacau e o sal.",
            "Coloque a massa em uma forma untada.",
            "Asse a 180 °C por aproximadamente 25 minutos.",
            "Espere esfriar antes de cortar."
        ]
    }
]


@app.route("/")
def index():
    return render_template("index.html", receitas=receitas)


@app.route("/receita/<int:receita_id>")
def receita(receita_id):
    receita_encontrada = next(
        (r for r in receitas if r["id"] == receita_id),
        None
    )

    if receita_encontrada is None:
        abort(404)

    return render_template(
        "receita.html",
        receita=receita_encontrada
    )


if __name__ == "__main__":
    app.run(debug=True)