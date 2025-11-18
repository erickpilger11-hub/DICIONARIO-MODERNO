meme_dict = {
            "CRINGE": "Algo vergonhoso ou constrangedor",
            "STALKEAR": "Investigar a vida de alguém online",
            'VLW' 'abreviação da palavra valeu'
            'CRUSH': 'uma pessoa que tem uma atração ou interrrese romantico pela outra',
            'SHIPPAR': 'torcer para que duas pessoas fiquem juntas',
            'TREND': 'algo que esta em alta nas redes sociais',
            'TRETA': 'confusão,briga,desentendimento'
            }
print(meme_dict.keys())

word = input("Digite uma palavra moderna que você não entende (escreva todo a palavra em letras maiúsculas): ")

if word in meme_dict.keys():
    # O que devemos fazer se a palavra for encontrada?
    print(meme_dict[word])
    
else:
    # O que devemos fazer se a palavra não for encontrada?
    print('essa palavra nao existe')
