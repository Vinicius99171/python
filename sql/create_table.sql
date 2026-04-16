-- Cria tabela de usuários exigida pelo sistema
CREATE TABLE IF NOT EXISTS usuarios (
  id INT AUTO_INCREMENT PRIMARY KEY,
  email VARCHAR(100) UNIQUE,
  senha VARCHAR(255),
  ativo BOOLEAN DEFAULT TRUE,
  tentativas_login INT DEFAULT 0,
  ultimo_login DATETIME
);

-- Exemplo de inserção (substitua a senha pelo hash gerado)
-- INSERT INTO usuarios (email, senha) VALUES ('admin@exemplo.com', '<HASH_DA_SENHA>');
