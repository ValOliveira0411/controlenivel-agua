# 💧 Controle de Níveis de Água

Sistema simples de monitoramento de um reservatório desenvolvido em **Python**, com exibição de alertas coloridos no terminal utilizando a biblioteca `colorama`.

---

## 📌 Objetivo

Simular o controle de níveis de água de um reservatório, exibindo mensagens com diferentes cores para facilitar a identificação do estado atual.

---

## 🧠 Funcionalidades

* Monitoramento de 5 níveis do reservatório
* Exibição de mensagens com cores no terminal
* Simulação de leitura em tempo real
* Código organizado com boas práticas de programação

---

## 🎨 Níveis do Reservatório

| Nível | Situação              | Cor         |
| ----- | --------------------- | ----------- |
| 1     | Muito baixo (CRÍTICO) | 🔴 Vermelho |
| 2     | Baixo                 | 🟡 Amarelo  |
| 3     | Médio                 | 🟢 Verde    |
| 4     | Alto                  | 🔵 Ciano    |
| 5     | Muito alto (ALERTA)   | 🔷 Azul     |

---

## 💻 Demonstração

```bash
┌──────────────────────────────────────────────┐
│      💧 MONITORAMENTO DO RESERVATÓRIO       │
└──────────────────────────────────────────────┘

🔴 Nível 1 - Muito baixo (CRÍTICO)
🟡 Nível 2 - Baixo
🟢 Nível 3 - Médio
🔵 Nível 4 - Alto
🔷 Nível 5 - Muito alto (ALERTA)

──────────────────────────────────────────────

✔ Sistema funcionando corretamente
⏱ Atualização simulada em tempo real

┌──────────────────────────────────────────────┐
│           ✔ FIM DO MONITORAMENTO            │
└──────────────────────────────────────────────┘
```

---

## 🛠 Tecnologias utilizadas

* Python 3
* Biblioteca `colorama`
* VS Code

---

## ▶️ Como executar o projeto

### 1. Clone o repositório

```bash
git clone https://github.com/seu-usuario/controle-nivel-agua.git
```

---

### 2. Acesse a pasta

```bash
cd controle-nivel-agua
```

---

### 3. Instale a dependência

```bash
pip install colorama
```

---

### 4. Execute o programa

```bash
python controle-niveis-de-agua.py
```

---

## 📂 Estrutura do projeto

```
controlenivel-agua/
│
├── controle-nivel-de-agua.py
└── README.md
```

---

## 🧩 Estrutura do Código

O projeto foi desenvolvido utilizando:

* Lista para armazenar os níveis do reservatório
* Funções para organização da lógica
* Biblioteca externa para estilização (colorama)
* Separação entre dados e lógica

---

## 🎯 Competências desenvolvidas

* Programação estruturada
* Organização de código
* Uso de bibliotecas externas
* Simulação de sistemas reais
* Boas práticas de desenvolvimento

---

## 👩‍💻 Autora

**Valeska Oliveira**

---

## 📌 Observação

Este projeto foi desenvolvido para fins educacionais, simulando um sistema básico de monitoramento de reservatório.

---