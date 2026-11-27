#include <stdio.h>
#include <string.h>

//o que todo jogador tem 
typedef struct {
    char nome[20];
    int hp;
    int energia;
} Personagem;

//Struct especifica: tem a base dentro + heroi e as 3 habilidades
typedef struct {
    Personagem base;
    char lado[10]; //marvel ou dc
    char heroi[20];
    char hab[3][30]; //nome das tres hab
    int danoMax[3];   //nome max de cada
    int custo[3];   //energia que gasta
} Heroi;

// Numero usado para sortear (muda conforme o jogo roda)
int semente = 1234;

// Retorna um numero aleatorio de 0 a 32767
int aleatorio() {
    semente = (semente * 1103 + 12345) % 32768;
    return semente;
}

// Sorteia um numero entre min e max
int sortear(int min, int max) {
    return min + aleatorio() % (max - min + 1);
}

// Preenche uma habilidade do heroi
void definirHab(Heroi *j, int i, char nome[], int dano, int custo) {
    strcpy((*j).hab[i], nome);
    (*j).danoMax[i] = dano;
    (*j).custo[i] = custo;
}

// Define o heroi e as habilidades de acordo com o lado e o numero sorteado
void definirHeroi(Heroi *j, int lado, int sorteado) {
    if (lado == 1) {
        strcpy((*j).lado, "Marvel");
        if (sorteado == 0) {
            strcpy((*j).heroi, "Homem de Ferro");
            definirHab(j, 0, "Raio Repulsor", 30, 0);
            definirHab(j, 1, "Missil", 45, 15);
            definirHab(j, 2, "Laser do Peito", 60, 30);
        } else if (sorteado == 1) {
            strcpy((*j).heroi, "Homem-Aranha");
            definirHab(j, 0, "Soco Aranha", 28, 0);
            definirHab(j, 1, "Teia Eletrica", 42, 15);
            definirHab(j, 2, "Sentido Aranha", 58, 30);
        } else {
            strcpy((*j).heroi, "Surfista Prateado");
            definirHab(j, 0, "Golpe da Prancha", 32, 0);
            definirHab(j, 1, "Raio Cosmico", 48, 15);
            definirHab(j, 2, "Explosao Cosmica", 65, 30);
        }
    } else {
        strcpy((*j).lado, "DC");
        if (sorteado == 0) {
            strcpy((*j).heroi, "Batman");
            definirHab(j, 0, "Batarangue", 28, 0);
            definirHab(j, 1, "Bomba de Fumaca", 42, 15);
            definirHab(j, 2, "Ataque das Sombras", 58, 30);
        } else if (sorteado == 1) {
            strcpy((*j).heroi, "Flash");
            definirHab(j, 0, "Soco Veloz", 30, 0);
            definirHab(j, 1, "Vortice", 45, 15);
            definirHab(j, 2, "Raio da Velocidade", 62, 30);
        } else {
            strcpy((*j).heroi, "Aquaman");
            definirHab(j, 0, "Golpe do Tridente", 30, 0);
            definirHab(j, 1, "Onda Gigante", 45, 15);
            definirHab(j, 2, "Furia dos Oceanos", 62, 30);
        }
    }
}

// Le os dados do jogador e sorteia o heroi
void criarJogador(Heroi *j, int numero) {
    char sorte, lado;
    int i;

    printf("--- Jogador %d ---\n", numero);
    printf("Nome do personagem: ");
    scanf("%s", (*j).base.nome);

    // a letra/numero da sorte muda o sorteio de cada partida
    printf("Digite uma letra ou numero da sorte: ");
    scanf(" %c", &sorte);
    semente = semente + sorte;
    for (i = 0; (*j).base.nome[i] != '\0'; i++) {
        semente = (semente + (*j).base.nome[i]) % 32768;
    }

    lado = '0';
    while (lado != '1' && lado != '2') {
        printf("Escolha o lado (1 - Marvel, 2 - DC): ");
        scanf(" %c", &lado);
    }

    definirHeroi(j, lado - '0', sortear(0, 2));
    (*j).base.hp = 250;
    (*j).base.energia = 50;
    printf("O destino escolheu: %s!\n\n", (*j).heroi);
}

// Mostra a ficha completa
void mostrarFicha(Heroi *j) {
    int i;
    printf("----- FICHA -----\n");
    printf("Nome: %s\n", (*j).base.nome);
    printf("Lado: %s | Heroi: %s\n", (*j).lado, (*j).heroi);
    printf("HP: %d | Energia: %d\n", (*j).base.hp, (*j).base.energia);
    for (i = 0; i < 3; i++) {
        printf("Habilidade %d: %s (dano %d a %d, custo %d)\n", i + 1,
               (*j).hab[i], (*j).danoMax[i] / 2, (*j).danoMax[i], (*j).custo[i]);
    }
    printf("\n");
}

// Turno de um jogador: escolhe a habilidade e tira vida do outro
void jogar(Heroi *atacante, Heroi *alvo) {
    char opcao;
    int h, dano, valida = 0;

    // ganha 10 de energia por turno (maximo 100)
    (*atacante).base.energia = (*atacante).base.energia + 10;
    if ((*atacante).base.energia > 100) {
        (*atacante).base.energia = 100;
    }

    printf("\nVez de %s (%s) - HP %d | Energia %d\n",
           (*atacante).base.nome, (*atacante).heroi, (*atacante).base.hp, (*atacante).base.energia);

    while (valida == 0) {
        printf("1 - %s (custo %d)\n", (*atacante).hab[0], (*atacante).custo[0]);
        printf("2 - %s (custo %d)\n", (*atacante).hab[1], (*atacante).custo[1]);
        printf("3 - %s (custo %d)\n", (*atacante).hab[2], (*atacante).custo[2]);
        printf("Escolha: ");
        scanf(" %c", &opcao);

        if (opcao < '1' || opcao > '3') {
            printf("Opcao invalida!\n");
        } else if ((*atacante).base.energia < (*atacante).custo[opcao - '1']) {
            printf("Energia insuficiente!\n");
        } else {
            valida = 1;
        }
    }

    h = opcao - '1';                          // posicao da habilidade (0, 1 ou 2)
    semente = semente + h;
    (*atacante).base.energia = (*atacante).base.energia - (*atacante).custo[h];

    // dano sorteado: de metade do maximo ate o maximo
    dano = sortear((*atacante).danoMax[h] / 2, (*atacante).danoMax[h]);
    (*alvo).base.hp = (*alvo).base.hp - dano;
    if ((*alvo).base.hp < 0) {
        (*alvo).base.hp = 0;
    }

    printf(">> %s usou %s e causou %d de dano em %s!\n",
           (*atacante).base.nome, (*atacante).hab[h], dano, (*alvo).base.nome);
}

int main() {
    Heroi j1, j2;
    int rodada = 1;

    printf("====== MARVEL x DC ======\n\n");
    criarJogador(&j1, 1);
    criarJogador(&j2, 2);

    mostrarFicha(&j1);
    mostrarFicha(&j2);

    // a luta continua enquanto os dois estiverem vivos
    while (j1.base.hp > 0 && j2.base.hp > 0) {
        printf("====== RODADA %d ======\n", rodada);
        printf("%s: HP %d | Energia %d\n", j1.base.nome, j1.base.hp, j1.base.energia);
        printf("%s: HP %d | Energia %d\n", j2.base.nome, j2.base.hp, j2.base.energia);

        jogar(&j1, &j2);
        if (j2.base.hp > 0) {
            jogar(&j2, &j1);
        }
        rodada++;
    }

    printf("\n====== FIM DA LUTA ======\n");
    if (j1.base.hp > 0) {
        printf("%s (%s) venceu com %d de HP!\n", j1.base.nome, j1.heroi, j1.base.hp);
    } else {
        printf("%s (%s) venceu com %d de HP!\n", j2.base.nome, j2.heroi, j2.base.hp);
    }

    return 0;
}