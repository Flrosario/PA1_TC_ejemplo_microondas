import graphviz

# 1. Configuramos el lienzo del diagrama
dot = graphviz.Digraph(comment='Autómata del Microondas', format='png')
dot.attr(rankdir='LR', size='10,10') # LR = De izquierda a derecha

# 2. Definimos los estados (q0 es doble círculo por ser de aceptación)
estados = ['q0', 'q1', 'q2', 'q3', 'q4', 'q5', 'q6', 'q7', 'q8', 
        'q11', 'q12', 'q13', 'q14', 'q15', 'q16', 'q17', 'q18', 'q19']

for q in estados:
    if q == 'q0':
        dot.node(q, q, shape='doublecircle', style='filled', fillcolor='lightblue')
    else:
        dot.node(q, q, shape='circle')

# 3. La Matriz de transiciones 
transiciones = {
    'q0':  {'N': 'q3',  'I': 'q14', 'X': 'q0', 'A': 'q1',  'C': 'q0',  'L': 'q2',  'P': 'q7',  'M': 'q11', 'F': 'q0'},
    'q1':  {'N': 'q1',  'I': 'q1',  'X': 'q0', 'A': 'q1',  'C': 'q0',  'L': 'q1',  'P': 'q1',  'M': 'q1',  'F': 'q1'},
    'q2':  {'N': 'q2',  'I': 'q2',  'X': 'q2', 'A': 'q2',  'C': 'q2',  'L': 'q0',  'P': 'q2',  'M': 'q2',  'F': 'q2'},
    'q3':  {'N': 'q4',  'I': 'q14', 'X': 'q0', 'A': 'q1',  'C': 'q3',  'L': 'q3',  'P': 'q7',  'M': 'q3',  'F': 'q3'},
    'q4':  {'N': 'q5',  'I': 'q14', 'X': 'q0', 'A': 'q1',  'C': 'q4',  'L': 'q4',  'P': 'q7',  'M': 'q4',  'F': 'q4'},
    'q5':  {'N': 'q6',  'I': 'q14', 'X': 'q0', 'A': 'q1',  'C': 'q5',  'L': 'q5',  'P': 'q7',  'M': 'q5',  'F': 'q5'},
    'q6':  {'N': 'q6',  'I': 'q14', 'X': 'q0', 'A': 'q1',  'C': 'q6',  'L': 'q6',  'P': 'q7',  'M': 'q6',  'F': 'q6'},
    'q7':  {'N': 'q8',  'I': 'q14', 'X': 'q0', 'A': 'q1',  'C': 'q7',  'L': 'q7',  'P': 'q7',  'M': 'q7',  'F': 'q7'},
    'q8':  {'N': 'q8',  'I': 'q14', 'X': 'q0', 'A': 'q1',  'C': 'q8',  'L': 'q8',  'P': 'q8',  'M': 'q8',  'F': 'q8'},
    'q11': {'N': 'q11', 'I': 'q16', 'X': 'q0', 'A': 'q1',  'C': 'q11', 'L': 'q11', 'P': 'q11', 'M': 'q12', 'F': 'q11'},
    'q12': {'N': 'q12', 'I': 'q16', 'X': 'q0', 'A': 'q1',  'C': 'q12', 'L': 'q12', 'P': 'q12', 'M': 'q13', 'F': 'q12'},
    'q13': {'N': 'q13', 'I': 'q16', 'X': 'q0', 'A': 'q1',  'C': 'q13', 'L': 'q13', 'P': 'q13', 'M': 'q11', 'F': 'q13'},
    'q14': {'N': 'q14', 'I': 'q14', 'X': 'q0', 'A': 'q17', 'C': 'q14', 'L': 'q14', 'P': 'q14', 'M': 'q14', 'F': 'q18'},
    'q15': {'N': 'q15', 'I': 'q15', 'X': 'q0', 'A': 'q17', 'C': 'q15', 'L': 'q15', 'P': 'q15', 'M': 'q15', 'F': 'q18'},
    'q16': {'N': 'q16', 'I': 'q16', 'X': 'q0', 'A': 'q17', 'C': 'q16', 'L': 'q16', 'P': 'q16', 'M': 'q16', 'F': 'q18'},
    'q17': {'N': 'q17', 'I': 'q17', 'X': 'q0', 'A': 'q17', 'C': 'q14', 'L': 'q17', 'P': 'q17', 'M': 'q17', 'F': 'q17'},
    'q18': {'N': 'q18', 'I': 'q18', 'X': 'q0', 'A': 'q19', 'C': 'q18', 'L': 'q18', 'P': 'q18', 'M': 'q18', 'F': 'q18'},
    'q19': {'N': 'q19', 'I': 'q19', 'X': 'q0', 'A': 'q19', 'C': 'q0',  'L': 'q19', 'P': 'q19', 'M': 'q19', 'F': 'q19'}
}

# 4. Algoritmo para agrupar flechas (ej. si I y F van a q0, dibuja una sola flecha "I, F")
aristas_agrupadas = {}
for estado_origen, rutas in transiciones.items():
    for simbolo, estado_destino in rutas.items():
        par = (estado_origen, estado_destino)
        if par not in aristas_agrupadas:
            aristas_agrupadas[par] = []
        aristas_agrupadas[par].append(simbolo)

# 5. Dibujar las flechas agrupadas
for (origen, destino), simbolos in aristas_agrupadas.items():
    etiqueta = ", ".join(simbolos)
    dot.edge(origen, destino, label=etiqueta)

# 6. Renderizar y guardar
print("Generando diagrama")
dot.render('diagrama_microondas_final', cleanup=True)
print("¡Éxito! Revisa el archivo 'diagrama_microondas_final.png' en tu carpeta TC.")