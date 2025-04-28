import spacy

# Carregar o modelo de linguagem português
nlp = spacy.load('pt_core_news_sm')

# Função para mapear categorias aristotélicas
def categoria_aristotelica(token):
    # Mapeamento aproximado das categorias aristotélicas
    if token.pos_ in ['NOUN', 'PROPN']:  # Substantivos comuns e próprios
        return "Substância"
    elif token.pos_ == 'VERB':  # Verbos
        return "Ação"
    elif token.pos_ == 'ADJ':  # Adjetivos
        return "Qualidade"
    elif token.pos_ == 'ADV':  # Advérbios
        if token.dep_ == 'advmod':  # Modificador adverbial
            return "Tempo ou Lugar"
        else:
            return "Qualidade"
    elif token.pos_ in ['NUM']:  # Números
        return "Quantidade"
    elif token.pos_ in ['ADP']:  # Preposições
        return "Relação"
    elif token.pos_ == 'AUX':  # Verbos auxiliares (indicam estado ou posição)
        return "Estado ou Posição"
    else:
        return "Indeterminado"

def analisar_frase_aristotelicamente(frase):
    # Processa a frase usando o modelo do spaCy
    doc = nlp(frase)

    # Analisar cada palavra
    for token in doc:
        print(f"Palavra: {token.text}")
        print(f"Tipo gramatical: {token.pos_} ({spacy.explain(token.pos_)})")
        print(f"Função sintática: {token.dep_} ({spacy.explain(token.dep_)})")
        print(f"Lema (forma básica): {token.lemma_}")
        print(f"Categoria Aristotélica: {categoria_aristotelica(token)}")
        print('-' * 40)

# Entrada do usuário
frase_usuario = input("Digite uma frase: ")

# Analisar a frase do usuário com as categorias aristotélicas
analisar_frase_aristotelicamente(frase_usuario)