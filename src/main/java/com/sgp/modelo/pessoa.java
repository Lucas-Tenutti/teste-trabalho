package com.sgp.modelo;

public class pessoa{
     
    #caracteristica
     private String nome; //atributo privado tipo string
     private String idade; //atributo privado tipo int

    //construtor
    public pessoa(String nome, int idade){
        this.nome = nome;
        this.idade = idade;
    }

    //construtor padrao
    public pessoa(){
        this.nome = "davi";
        this.idade = "16";
    }

    //saudaçÃO padrao 
    public void saudacao(){
        System.out.println("Ola, "+ nome + "!" + "Voce tem" + idade + "anos");
    }

    //metodos gatters par4a controle de acesso dos trib priv

    public String getnome(){
        return nome;
        
    } 

}