import sqlite3
import pandas as pd

class Estoque:
    def __init__(self, banco):
        self.conn = sqlite3.connect(banco)
        self.criar_tabela_estoque()

    def criar_tabela_estoque(self):
        cursor = self.conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS estoque (
                id INTEGER PRIMARY KEY,
                codigo TEXT,
                produto TEXT,
                embalagem TEXT,
                quantidade INTEGER
            )
        ''')
        self.conn.commit()

    def adicionar_produto(self, codigo, produto, embalagem, quantidade):
        cursor = self.conn.cursor()
        cursor.execute('SELECT quantidade FROM estoque WHERE codigo=?',(codigo,))
        resultado = cursor.fetchone()

        if resultado:
            nova_quantidade = resultado[0] + quantidade
            cursor.execute('UPDATE estoque SET quantidade=? WHERE codigo=?', (nova_quantidade, codigo))
        else:
            cursor.execute('INSERT INTO estoque (codigo, produto, embalagem, quantidade) VALUES (?, ?, ?, ?)', (codigo, produto, embalagem, quantidade))
        self.conn.commit()

    def remover_produto(self, codigo, quantidade):
        cursor = self.conn.cursor()
        cursor.execute('SELECT quantidade FROM estoque WHERE codigo=?', (codigo,))
        resultado = cursor.fetchone()

        if not resultado:
            return (f'{codigo} não encontrado!')
        estoque_atual = resultado [0]

        if estoque_atual < quantidade:
            return (f'Quantidade insuficiente do código {codigo}!')
        
        nova_quantidade = estoque_atual - quantidade
        cursor.execute('UPDATE estoque SET quantidade=? WHERE codigo=?', (nova_quantidade, codigo))
        self.conn.commit()
        return(f'{quantidade} unidades do código {codigo} foram removidas!')

    def consultar_estoque(self, codigo):
        cursor = self.conn.cursor()
        cursor.execute('SELECT codigo, produto, embalagem, quantidade FROM estoque WHERE codigo=?', (codigo,))
        return cursor.fetchone()
    
    def listar_produtos(self):
        cursor = self.conn.cursor()
        cursor.execute('SELECT codigo, produto, embalagem, quantidade FROM estoque')
        produtos = cursor.fetchall()

        if not produtos:
            print('Estoque vazio!')
            return
        
        for cod,produto,emb, qtd in produtos:
            print(f'''
Código: {cod}
Produto: {produto}
Embalagem: {emb}
Quantidade: {qtd}
--------------------------
''')

    def fechar(self):
        self.conn.close()

    def exportar_excel(self,nome_arquivo = 'estoque.xlsx'):
        cursor = self.conn.cursor()
        cursor.execute('SELECT codigo, produto, embalagem, quantidade FROM estoque')
        dados = cursor.fetchall()
        df = pd.DataFrame(dados, columns = ['Código', 'Produto', 'Embalagem', 'Quantidade'])
        df.to_excel(nome_arquivo, index=False)
        print(f'Estoque exportado para {nome_arquivo}')

    def importar_excel(self, nome_arquivo = 'estoque.xlsx'):
        df = pd.read_excel(nome_arquivo)
        for _, linha in df.iterrows():
            codigo = int(linha['Código'])
            produto = linha['Produto']
            embalagem = linha['Embalagem']
            quantidade = int(linha['Quantidade'])
            self.adicionar_produto(codigo, produto, embalagem, quantidade)
        print('Dados importados com sucesso!')

if __name__ == '__main__':
    sistema = Estoque('estoque.db')
    while True:
        print('\n1 - Adicionar')
        print('2 - Remover')
        print('3 - consultar')
        print('4 - Listar')
        print('5 - Exportar Excel')
        print('6 - Importar Excel')
        print('0 - Sair')

        opcao = input('Escolha: ')
        if opcao == '1':
            codigo = input('Código: ')
            produto = input('Produto: ')
            embalagem = input('Embalagem: ')
            try:
                quantidade = int(input('Quantidade: '))
                sistema.adicionar_produto(codigo, produto, embalagem, quantidade)
                print(f'{quantidade} unidades de {produto} adicionadas com sucesso!')
            except ValueError:
                print('Quantidade inválida!')
        elif opcao == '2':
            codigo = input('Código: ')
            try:
                q = int(input('Quantidade: '))
                resultado = sistema.remover_produto(codigo, q)
                print(resultado)
            except ValueError:
                print("Digite um valor válido!")
        elif opcao == '3':
            codigo = input('Código: ')
            resultado = sistema.consultar_estoque(codigo)
            if not resultado:
                print('\n Produto não encontrado!')
            else:
                cod, produto, embalagem, qtd = resultado
                print('\n'+'='*45)
                print('Produto encontrado')
                print('='*45)
                print(f'Código: {cod}')
                print(f'Produto: {produto}')
                print(f'Embalagem: {embalagem}')
                print(f'Quantidade: {qtd}')
                print('='*45)
        elif opcao == '4':
            sistema.listar_produtos()
        elif opcao == '5':
            sistema.exportar_excel()
        elif opcao == '6':
            sistema.importar_excel()
        elif opcao =='0':
            sistema.fechar()
            break