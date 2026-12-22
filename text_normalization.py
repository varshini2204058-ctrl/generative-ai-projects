import re

from streamlit import exception

class TextNormalization:
    def __init__(self,data):
        if type(data) == str:
            self.data = data
        else:
            exit()
    def remove_html_tags(self)->str:
        self.data =re.sub(r'</?[a-zA-Z0-9]+>','',self.data)
    def remove_urls(self)->str:
        self.data = re.sub(r'https?://www\.[a-zA-Z0-9]+\.[a-zA-Z0-9]{2,}','',self.data)
    def remove_lowercase(self)->str:
        self.data = self.data.lower()
    def expand_contractions(self)->str:
        import contractions
        self.data = contractions.fix(self.data)
    def handling_emojis(self)->str:
        import emoji 
        try:
            option = int(input(''' 
                        select option 
                        Replace Emoji - option 1 
                        Text Emoji - option 2
            '''))
            if option == 1:
                self.data = emoji.replace_emoji(self.data,'')
            elif option == 2:
                self.data = emoji.demojize(self.data)
            else:
                print('Invalid option')
        except Exception as e:
            print(f'Error: {e}')
    def correct_spelling(self)->str:
        from textblob import TextBlob
        self.data = str(TextBlob(self.data).correct())
    def remove_punctuations(self)->str:
        import string,re
        punc = string.punctuation
        self.data=re.sub(f'[{punc}]','',self.data)
    def remove_Whitespace(self)->str:
        self.data =re.sub(r'\s+',' ',self.data)
    def remove_duplicate_contents(self)->str:
        data = []
        for sentence in self.data.split('\n'):
            sentence = sentence.strip()
            if sentence and sentence not in data:
                data.append(sentence)

        self.data = '\n'.join(data)
    def tokenize(self)->str:
        pass


        
        