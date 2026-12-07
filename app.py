import json # slide 33
from flask import Flask, render_template, request, redirect # slides 98, 116, 132

app = Flask(__name__) # slide 99

# liste de dictionnaires (slides 32, 138)
persons = [
    {"nom": "nom1", "prenom": "prenom1", "points": 5},
    {"nom": "nom2", "prenom": "prenom2", "points": 10},
    {"nom": "nom3", "prenom": "prenom3", "points": 15},
]


# slide 41
def resume():
    lignes = len(persons)
    points = 0
    for p in persons: # boucle for (slide 38)
        points += p["points"]
    return lignes, points


@app.route('/') # route (slide 105)
def index():
    lignes, points = resume()
    return render_template('index.html', persons=persons, lignes=lignes, points=points) # slide 133


@app.route('/formAdd')
def formAdd():
    return render_template('formAdd.html')


@app.route('/addPerson', methods=['POST']) # POST (slide 131)
def addPerson():
    nom = request.form['nom']# slide 132
    prenom = request.form['prenom']
    points = request.form['points']

    persons.append({"nom": nom, "prenom": prenom, "points": int(points)}) # slides 27, 31

    return redirect('/')


@app.route('/formDelete')
def formDelete():
    return render_template('formDelete.html')


@app.route('/deletePerson', methods=['POST'])
def deletePerson():
    id = request.form['id']

    persons.pop(int(id) - 1) # slide 27

    return redirect('/')


@app.route('/dataJson')
def dataJson():
    lignes, points = resume()
    resultat = {"data": persons, "lignes": lignes, "points": points}# slide 31
    donnees_json = json.dumps(resultat) # slide 33
    return render_template('dataJson.html', donnees_json=donnees_json)


if __name__ == '__main__':
    app.run(debug=True, port=5000)# slide 137
