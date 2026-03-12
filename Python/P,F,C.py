import random

def main():
   print ("Bienvenue dans le jeu !")
   print("Pierre, Feuille ou Ciseaux ?")
   choix_joueur = input("Ton choix : ").lower()
   choix_dispo =["pierre", "feuille", "ciseaux"]
   while True:
   
      while choix_joueur not in choix_dispo :
         print("Ce choix est indisponible, reessayer !")
         choix_joueur = input("Ton choix : ").lower()

      choix_ordi = random.choice(choix_dispo)
      print("Vous avez choisi : ",choix_joueur)
      print("L'ordinateur a choisi : ",choix_ordi)

      if choix_joueur == choix_ordi :
         print ("Match nul")
      elif choix_joueur == "pierre" and choix_ordi == "ciseaux"\
         or choix_joueur == "feuille" and choix_ordi == "pierre"\
         or choix_joueur == "ciseaux" and choix_ordi == "feuille" :
         print ("Vous avez gagné ! Exellent.")
      else:
         print ("Vous avez perdu ! AhAhAhaahh Dommage eheh")

      rejouer = input("Voulez vous rejouer ? (oui/non) ").lower()
      if rejouer == "oui":
            print("Pierre, Feuille ou Ciseaux ?")
            choix_joueur = input("Ton choix : ").lower()
      else :
            print("Merci d'avoir joué !")
            break
      
if __name__ == "__main__":
    main()
