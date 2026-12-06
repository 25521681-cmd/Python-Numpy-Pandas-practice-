import numpy as np
import pandas as pd

class pokemon_Info_Bot:

    def __init__(self):
        print('Bot: Welcome to Pokemon bot info, I will help you find information about any pokemon you like, just give me a name')
        self.data = pd.read_csv('data.csv')
        self.user_query = ''
        self.pokemon_dict = set()
        self.pokemon_key = []
        self.user_query_count = 0
        self.random_game = np.random.default_rng()
        
    def first_process(self):
        pokemon_name = self.data['Name'].to_string(index = False)
        pokemon_name = pokemon_name.split()
        for name in pokemon_name:
            self.pokemon_dict.add(name.lower())
        
    def update_user_query(self, user_query):
        user_query = user_query.lower()
        self.user_query = user_query.split()
        self.user_query_count += 1

    def processing_user_query(self):
        for query in self.user_query:
            if query in self.pokemon_dict:
                self.pokemon_key.append(query)

    def provide_answer(self):
        if len(self.pokemon_key) > 0:
            print('Bot: Here is the answer I find: ')
            for key in self.pokemon_key:
                print(self.data[self.data['Name'] == key.capitalize()])
            print('Bot: I feel free when you ask another question and you can exit by type EXIT or I can tell you a really interesting fact about pokemon by type fact')
        else:
            print('Bot: My data is not enough to answer this question, please try again or you can exit by type EXIT')

    def split_fact(self):
        random_fact = self.random_game.integers(0, 151)
        print('Here is the really interesting fact: ')
        print(self.data.loc[random_fact])

    def data_cleaning(self):
        self.pokemon_key, self.user_query = [], ''

if __name__ == '__main__':

    poke_bot = pokemon_Info_Bot()
    poke_bot.first_process()
    while True:
        user_input = input('You: ')
        user_input = user_input.lower()
        if user_input == 'exit':
            print('Bot: Exit sucessfully')
            break
        else:
            poke_bot.update_user_query(user_input)
            poke_bot.processing_user_query()
            poke_bot.provide_answer()
            wanna_split_fact = input('You: ')
            wanna_split_fact = wanna_split_fact.lower()
            if wanna_split_fact == 'exit':
                print('Bot: Exit sucessfully')
                poke_bot.data_cleaning()
                break
            if wanna_split_fact == 'fact':
                poke_bot.split_fact()
            poke_bot.data_cleaning()
    
    
    
