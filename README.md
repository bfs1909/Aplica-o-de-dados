🔐 Classificador de Dados

Este projeto consiste em uma aplicação desenvolvida em Python para realizar a leitura e classificação de dados provenientes de um arquivo CSV, organizando os campos de acordo com seu nível de acesso e sensibilidade.

A aplicação utiliza Pandas para manipulação e análise dos dados e Streamlit para disponibilizar uma interface visual simples e interativa.

🎯 Objetivo

O objetivo do projeto é demonstrar uma forma simples de classificar e analisar informações presentes em uma base de dados, identificando campos como:

🟢 Públicos: informações que podem ser disponibilizadas sem restrições específicas.
🟡 Privados: informações que devem possuir algum controle de acesso.
🔴 Sensíveis: informações que exigem maior proteção devido à sua natureza.
⚪ Não classificados: campos que não possuem uma classificação previamente definida.

🛠️ Tecnologias utilizadas
- Python
- Pandas
- Streamlit
- CSV
- Git/GitHub

🔄 Possíveis melhorias

Como evolução do projeto, podem ser implementadas funcionalidades como:

- Upload de diferentes arquivos CSV diretamente pela interface;
- Classificação automática de novas colunas;
- Exportação do resultado para CSV ou Excel;
- Criação de gráficos e indicadores;
- Busca e filtros por classificação;
- Cadastro de novas regras de classificação;
- Identificação automática de possíveis dados pessoais;
- Integração com bancos de dados;
- Implementação de regras relacionadas à LGPD;
- Criação de um catálogo ou dicionário de dados;
- Registro das alterações realizadas nas classificações.