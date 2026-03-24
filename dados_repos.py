from pipeline_repos import DadosRepositorios, ManipulaRepositorios

# LOAD & TRANSFORM
amazon_rep = DadosRepositorios('amzn')
language_amzn = amazon_rep.cria_df_linguagens()
print(language_amzn)

netflix_rep = DadosRepositorios('netflix')
language_netflix = netflix_rep.cria_df_linguagens()
print(language_netflix)

# SALVANDO DADOS

language_amzn.to_csv('dados/amazon.csv')
language_netflix.to_csv('dados/netflix.csv')

new_repo = ManipulaRepositorios('YanGermanoSantos')

name_repo = 'linguagens-repositorios-empresas'
new_repo.cria_repo(name_repo)

new_repo.add_arquivo(name_repo, 'amazon.csv', 'dados/amazon.csv')
new_repo.add_arquivo(name_repo, 'netflix.csv', 'dados/amazon.csv')