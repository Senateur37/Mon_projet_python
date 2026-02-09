from flask import render_template,Flask,request,redirect,url_for
app=Flask(__name__)
#Importer le SGBD MYSQL 
import mysql.connector

#Configuration de SGBD 
def get_db_connection():
    try:
        connection=mysql.connector.connect(
            host="localhost",
            user="root",
            password='',
            database='projetpython'
        )
        return connection
    except mysql.connector.Error as err:
        print('Erreur de connexion avec le serveur de BD ')
#tester la connexion avec le serveur ed BD 
get_db_connection()
connection=get_db_connection()
cursor=connection.cursor(dictionary=True)
#Route Pour la page d'accueil 
@app.route('/')
def Accueil():
    sql="select * from produits"
    cursor.execute(sql)
    res:any=cursor.fetchall()
    
    return render_template('index.html',data=res)


#Route Contact 
@app.route('/contact')
def Contact():
    return render_template('contact.html')

#Route Boutique 
@app.route('/Boutique')
def Shop():
    return render_template('boutique.html')
#Route Carte 
@app.route('/Cart')
def Cart():
    return render_template('cart.html')
#Route Carte 
@app.route('/Cheackout')
def Cheackout():
    return render_template('Cheackout.html')
#Route Login Admin 
@app.route('/admin')
def LoginAdmin():
    return render_template('Admin/login.html')
#Route Login Admin 
@app.route('/dashboard')
def Dashboard():
    return render_template('Admin/dashboard.html')
#Route Ajout Produit 
@app.route('/Produit/Ajout',methods=['GET','POST'])
def AddProduct():
    msg=''
    if(request.form):
        nom=request.form['nom']
        prix=request.form['prix']
        reference=request.form['reference']
        qte=request.form['qte']
        description=request.form['description']
        #Requete SQL
        sql="insert into produits values('',%s,%s,%s,%s,%s)"
        values=(prix,nom,description,reference,qte)
        #Execution de requete 
        cursor.execute(sql,values)
        connection.commit()
        # Message de success
        msg='Produit ajouté avec succée'
        return redirect(url_for('getAllProduct'))
    return render_template('Admin/Produits/ajout.html',msg=msg)
    
#Route Lister Produits
@app.route('/Produits')
def getAllProduct():
    #Requete SQL 
    sql="select * from produits"
    cursor.execute(sql)
    resultat=cursor.fetchall()
    return render_template('Admin/Produits/afficher.html',resultat=resultat)
#Route Inscription Admin 
@app.route('/inscription')
def Inscription():
    return render_template('Admin/inscrire.html')

#Route pour recupérer le contenu de formulaire de login 
@app.route('/recuperer',methods=['POST'])
def recuperation():
    nom=request.form['firstname']
    prenom=request.form['lastname']
    email=request.form['email']
    pwd=request.form['mdp']
    return render_template('Admin/recupération.html',name=nom,pseudo=email,mdp=pwd,prenom=prenom)
#Route pour recupérer le contenu de formulaire d'inscription 
@app.route('/inscription',methods=['POST'])
def getInfosUsers():
    nom=request.form['firstname']
    prenom=request.form['lastname']
    email=request.form['email']
    pwd=request.form['mdp']
    return render_template('Admin/recupération.html',name=nom,pseudo=email,mdp=pwd,prenom=prenom)
# Route Pour supprimer un produit 
@app.route('/Produit-delete/<int:id>')
def deleteProduit(id):
    #Requete SQL 
    sql="delete from produits where idProduit=%s"
    cursor.execute(sql,(id,))
    connection.commit()
    return redirect(url_for('getAllProduct'))# getAllProduct =nom de la fonction
# Route Pour modifier un produit
@app.route('/Produit/Modifier/<int:id>', methods=['GET','POST'])
def modifierProduit(id):
    msg = ''
    if request.method == 'POST':
        prix = request.form.get('prix')
        nom = request.form.get('nom')
        description = request.form.get('description')
        reference = request.form.get('reference')
        qte = request.form.get('qte')
        sql = "UPDATE produits SET prix=%s, nomProduit=%s, description=%s, reference=%s, quantite=%s WHERE idProduit=%s"
        values = (prix, nom, description, reference, qte, id)
        cursor.execute(sql, values)
        connection.commit()
        msg = 'Produit modifié avec succès'
        return redirect(url_for('getAllProduct'))
    else:
        sql = "SELECT * FROM produits WHERE idProduit=%s"
        cursor.execute(sql, (id,))
        produit = cursor.fetchone()
        return render_template('Admin/Produits/modifier.html', produit=produit, msg=msg)
#bouton de recherche
@app.route('/recherche', methods=['POST'])
def recherche():
    query = request.form.get('query')
    sql = "SELECT * FROM produits WHERE nomProduit LIKE %s"
    cursor.execute(sql, ('%' + query + '%',))
    results = cursor.fetchall()
    return render_template('Admin/Produits/recherche.html', resultat=results)

#démarrer l'application sur le serveur 
# le projet python sa démarre par défaut sur le port 5000
app.run(debug=True ,port=8080)