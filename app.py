from flask import Flask, render_template, request, abort, redirect, url_for
from dados import buscar_restaurante

app = Flask(__name__)

cardapio_web = {}

def cardapio_ou_erro():
    cardapio = buscar_restaurante()

    if not cardapio:
        abort(503, descripition='Não foi possível carregar os dados dos restaurantes')
    return cardapio

def cardapio_completo():
    base = cardapio_ou_erro()
    completo = {}
    completo.update(base)
    for restaurante, itens in cardapio_web.items():
        if restaurante in completo:
            completo[restaurante] = completo[restaurante] + itens
        else:
            completo[restaurante] = itens
            return completo


    return completo

@app.route('/', methods=['GET', 'POST'])
def inicio():
    if request.method == 'POST':
        restaurante = request.form.get('restaurante_nome').strip()
        prato = prato = request.form.get('prato_nome').strip()
        preco = preco = request.form.get('preco_nome').strip()
        descricao = descricao = request.form.get('descricao_nome').strip()

        if restaurante and prato:
            if restaurante not in cardapio_web:
                cardapio_web[restaurante] = []

            cardapio_web[restaurante].append({
                    "item": prato,
                    "price": preco,
                    "description": descricao
                })
            return redirect(url_for('inicio'))
    
    cardapio = cardapio_completo()
    restaurantes = sorted(cardapio.keys())
    escolha = request.args.get('restaurante')
    itens = []
    titulo = 'Cardápios'
    subtitulo = 'Escolha um restaurante na lista'
    selecionado = None

    if escolha:
        if escolha not in cardapio:
            abort(404, descripition='Restaurante não encontrado')

        itens = cardapio[escolha]
        titulo = escolha
        subtitulo = 'Cardápio'
        subtitulo = escolha

    return render_template(
        'lista.html',
        titulo = titulo,
        subtitulo = subtitulo,
        itens = itens,
        restaurantes = restaurantes,
        selecionado = selecionado
    )

if __name__ == '__main__':
    app.run(debug=True)