CREATE DATABASE IF NOT EXISTS db_menu;
USE db_menu;

CREATE TABLE IF NOT EXISTS tb_usuarios (
    id_usuario INT AUTO_INCREMENT NOT NULL,
    nome_usuario VARCHAR(60) NOT NULL UNIQUE,
    senha VARCHAR(255) NOT NULL,
    CONSTRAINT PK_tb_usuarios PRIMARY KEY (id_usuario)
);

CREATE TABLE IF NOT EXISTS tb_pratos (
    id_prato INT AUTO_INCREMENT NOT NULL,
    nome_prato VARCHAR(60) NOT NULL,
    descricao VARCHAR(300),
    preco DECIMAL(7, 2) NOT NULL,
    categoria VARCHAR(60) NOT NULL,
    id_restaurante INT NOT NULL,
    CONSTRAINT PK_tb_pratos PRIMARY KEY (id_prato),
    CONSTRAINT FK_tb_pratos_usuarios FOREIGN KEY (id_restaurante) 
        REFERENCES tb_usuarios (id_usuario))