from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

lista_tarefas = [
    "Aprender HTNL",
    "lutar MMA",
    "Fazer o almoço"
]

@app.route('/',methods=['GET','POST'])
def index():

    if request.method == 'POST':
        nova_tarefa = request.form.get('tarefa')
        lista_tarefas.append(nova_tarefa)
        return redirect(url_for('index'))
    
    
    
    return render_template('index.html', tarefas=lista_tarefas)

if __name__ == '__main__':
    app.run(debug=True) 