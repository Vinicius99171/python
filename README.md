# Sistema de Autenticação (Flask + MySQL)

Resumo rápido:
- Autenticação com senha hasheada (Werkzeug)
- Bloqueio após 3 tentativas
- Primeiro acesso força troca de senha
- Área protegida `/dashboard`

Passos de instalação (Windows):

1. Crie um ambiente virtual (opcional):
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

2. Instale dependências:
```powershell
python -m pip install -r requirements.txt
```

3. Crie o banco e a tabela (ajuste credenciais em `config.py`):
```sql
-- usar arquivo sql/create_table.sql
```

4. Crie um usuário inicial (opcional):
```powershell
python scripts/create_user.py
```

5. Rode a aplicação:
```powershell
python app.py
```

Abra http://127.0.0.1:5000 no navegador.
