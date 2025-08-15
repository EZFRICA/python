# TODO: define the 'EXPECTED_BAKE_TIME' constant
EXPECTED_BAKE_TIME = 40

def bake_time_remaining(time_actual):
    """Calculez le temps de cuisson restant.

    :param elapsed_bake_time : temps de cuisson entier déjà écoulé.
    :return : int temps de cuisson restant dérivé de 'EXPECTED_BAKE_TIME'.

    Fonction qui prend les minutes réelles de lasagne dans le quatre comme
    un argument et ajouter combien de minutes la lasagne a encore besoin de cuire
    basé sur le `EXPECTED_BAKE_TIME`.
    """
    return EXPECTED_BAKE_TIME - time_actual

# TODO: define the 'preparation_time_in_minutes()' function
#       and consider using 'PREPARATION_TIME' here

def preparation_time_in_minutes(number_of_layers):
    return number_of_layers * 2

# TODO: define the 'elapsed_time_in_minutes()' function

def elapsed_time_in_minutes(number_of_layers, elapsed_bake_time):
    """
    Return elapsed cooking time.

    This function takes two numbers representing the number of layers & the time already spent 
    baking and calculates the total elapsed minutes spent cooking the lasagna.
    """
    return preparation_time_in_minutes(number_of_layers) + elapsed_bake_time