-- Banco de dados do Sistema de Cadastro de Alunos
CREATE DATABASE IF NOT EXISTS cadastro_alunos
CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

USE cadastro_alunos;

CREATE TABLE IF NOT EXISTS alunos (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(120) NOT NULL,
    idade INT NOT NULL,
    turma VARCHAR(40) NOT NULL,
    email VARCHAR(120),
    criado_em TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
