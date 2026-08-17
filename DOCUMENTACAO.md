# Documentação do Projeto — PIT II

## Identificação
Aluno: Jonatas Oliveira Camargo  
RGM: 34270094

## Projeto
Aplicação responsiva para venda online de cupcakes gourmet, desenvolvida como continuidade da PIT I.

## Contexto da PIT I
A primeira etapa concentrou-se no levantamento de requisitos, histórias de usuário, critérios de aceitação e organização do backlog. Foram priorizadas as funcionalidades de catálogo/vitrine virtual, pedidos, pagamento e entrega.

## Objetivo da PIT II
Converter os requisitos definidos na PIT I em uma solução funcional, permitindo ao usuário visualizar produtos, adicionar cupcakes ao carrinho, informar seus dados, escolher pagamento e entrega, registrar o pedido e acompanhar um status simplificado.

## Requisitos funcionais
- Exibir catálogo de cupcakes.
- Mostrar nome, descrição e preço.
- Permitir adicionar itens ao carrinho.
- Calcular o valor total.
- Solicitar nome, telefone e endereço.
- Permitir escolher a forma de pagamento.
- Permitir escolher entrega ou retirada.
- Validar campos obrigatórios.
- Registrar o pedido no banco de dados.
- Exibir confirmação da compra.
- Apresentar status simplificado do pedido.

## Requisitos não funcionais
- Interface simples e responsiva.
- Navegação clara.
- Mensagens de validação compreensíveis.
- Organização do código em camadas.
- Persistência local em SQLite na versão Flask.
- Versionamento em GitHub.

## Tecnologias
- Front-end: HTML5, CSS3 e JavaScript.
- Back-end: Python com Flask.
- Banco de dados: SQLite.
- Arquitetura: separação inspirada em MVC.
- Hospedagem da demonstração: GitHub Pages.

## Fluxo principal
1. Usuário acessa a vitrine.
2. Seleciona cupcakes.
3. Itens são adicionados ao carrinho.
4. Sistema calcula o total.
5. Usuário informa dados pessoais.
6. Escolhe pagamento e modalidade de entrega.
7. Sistema valida os campos.
8. Pedido é enviado ao back-end na versão Flask.
9. Back-end recalcula o total e registra o pedido.
10. Sistema confirma o pedido e apresenta status inicial.

## Melhorias em relação à PIT I
A PIT I definiu a especificação ágil inicial. Nesta etapa, os requisitos foram transformados em interface funcional, carrinho, validações, seleção de pagamento e entrega, persistência de pedidos e feedback ao usuário. Também foi criada uma versão pública demonstrável pelo GitHub Pages.
