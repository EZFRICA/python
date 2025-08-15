""" Raindrops """

def convert(number):
    resultat = ""
    tableau = [(3, "Pling"), (5, "Plang"), (7, "Plong")]
    for i, son in tableau:
        print(i,son)
        if number % i == 0:
            resultat += son
    if resultat == "":
        return str(number)
    else:
        return resultat

    # if number % 3 == 0 and number % 5 == 0 and number % 7 == 0:
    #     return "PlingPlangPlong"
    # if number % 3 == 0 and number % 5 == 0:
    #     return "PlingPlang"
    # if number % 3 == 0 and number % 7 == 0:
    #     return "PlingPlong"
    # if number % 5 == 0 and number % 7 == 0:
    #     return "PlangPlong"
    # if number % 7 == 0:
    #     return "Plong"
    # if number % 5 == 0:
    #     return "Plang"
    # if number % 3 == 0:
    #     return "Pling"
    # return str(number)
