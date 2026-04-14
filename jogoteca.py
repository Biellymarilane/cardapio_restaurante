from flask import Flask, render_template # esta função chama e importa o flask

class Jogo:
    def __init__(self, nome, categoria, console): # criou uma classe e depois uma def para adicionar os atributos, depois a variável para chamar os atributos
        self.nome=nome
        self.categoria=categoria
        self.console=console

app = Flask(__name__) # cria uma variável para chamar flask

@app.route('/inicio') # ele cria um método, onde tem variáveis para colocar cada caracteristica de acordo com seus atributos e subir para um site
def ola():
    jogo1 = Jogo('Tetris', 'Puzzle', 'Atari')
    jogo2 = Jogo('God of War', 'Rack n Slash', 'PS2')
    jogo3 = Jogo('Mortal Kombat', 'Luta', 'PS2')
    lista = [jogo1, jogo2, jogo3] # cria uma lista para armazenar as variáveis
    return render_template('lista.html', titulo='Jogos', jogos=lista) # ele retorna o render_template com atributos da lista.html para ser possivel acessar as informações no site

app.run()