import numpy as np
import pandas as pd

def pokemon_bot(user_input: str):
        data = pd.read_csv("data.csv")
        pokemon = user_input
        #Data processing
        pokemon_mock_key = data["Name"].to_string().split()
        pokemon_key = []
        for mock_key in pokemon_mock_key:
            if not(mock_key[0] >= '0' and mock_key[0] <= '9'):
                pokemon_key.append(mock_key)
        user_comment = pokemon.split()
    
        #Algorithm processing:
        bot_reply = 'Sorry I cant find this data, check your answer'
        ans_key = []
        for input in user_comment:
            for key in pokemon_key:
                if input.lower() == key.lower():
                    ans_key.append(key)
    
        #Bot answer
        data = pd.read_csv("data.csv", index_col = 'Name')
        if len(ans_key) == 0:
            print(bot_reply)
        else:
            print('Bot: Here is the related answer I found: ')
            for key in ans_key:
                print(data.loc[key])

if __name__ == '__main__':
    user_query = 0
    while True:
        if user_query == 0:
            print('Bot: Welcome to pokemon bot info, I will help you find the information of any pokemon pet you like: ')
        else:
            print('Bot: You can print 1 to exit or continuing searching pokemon info if you like: ')
        user_comment = input('You: ')
        if user_comment == '1':
            print('Exit succesfully!')
            break
        else:
            pokemon_bot(user_comment)
            user_query += 1
