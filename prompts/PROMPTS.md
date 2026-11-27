# Prompts do kit — cole no Claude (Claude Desktop, Mac ou Windows)

Troque o que está entre `< >`. Cada prompt é um passo do processo; a ordem importa.

---

## 1. Descobrir quais apps valem para você

```
Com base no que você sabe de mim e das conversas que tivemos, liste as ferramentas, páginas e
planilhas que eu uso toda semana (ou que eu deveria ter). Para cada uma, diga:
1. quantas vezes por semana eu uso (ou usaria);
2. se ela precisa me alcançar: me avisar, abrir por atalho, ficar na barra de menus ou mexer nos meus arquivos;
3. se é parecida com outra da lista.
Passe tudo pelo filtro do app (três perguntas): 3 vezes ou mais por semana = app; precisa me alcançar = app; parecida com outra =
vira uma aba da outra, não app novo. O resto fica como página (artifact).
Termine com as 2 ou 3 que eu devo transformar em app primeiro, começando pela que mais come o meu tempo,
e uma frase de porquê para cada. Não construa nada ainda.
```

Quer conferir a decisão fora do Claude? Passe a lista para o `apps.py` (ver README).

## 2. Construir o primeiro app (o que mais come o seu tempo)

```
Faça um artifact para <a tarefa que mais come o meu tempo, ex.: "acompanhar onde vai o meu dia">.
Quero usar como app instalado no computador, então:
- uma tela só, limpa, letras grandes;
- <se precisar me alcançar> me avise com notificação quando <condição>;
- guarde os meus dados entre uma abertura e outra;
- ponha um botão "Instalar como app" no topo.
Antes de escrever, me diga em 5 linhas o que a tela vai ter. Depois construa.
```

Exemplo pronto para colar: `exemplos/onde-foi-meu-tempo.html` ("Transforme este HTML num artifact e
ponha um botão de instalar como app").

Depois: menu do título do artifact (ou botão direito) → **Install as app** → **Install**. Não aparece? Atualize o
Claude Desktop (Mac: Claude › Check for Updates; Windows: Help › Check for Updates).

## 3. Trazer o que você já tem

```
Este é um projeto/página que eu já uso: <cole a URL, o código ou um print>.
Transforme isto num artifact que faz o mesmo, com o mesmo visual. Mantenha os nomes e a ordem das telas.
Me diga o que não deu para trazer (servidor, banco de dados, senhas) antes de terminar.
```

## 4. Dar cara de app (ícone e nome)

```
Crie um ícone simples para este app: <ideia, ex.: "relógio amarelo sobre fundo preto">, e use como
ícone do artifact. Nome curto, de uma ou duas palavras.
```

## 5. Juntar o que você ainda faz fora

```
Liste tudo o que eu ainda faço FORA deste app para terminar <o trabalho, ex.: "um vídeo">.
Pegue o que eu mais faço e adicione como uma ABA nova deste app (não um app novo).
Se precisar de um serviço que eu já conectei ao Claude (conector), use esse conector.
Antes de gastar qualquer crédito do serviço, me mostre quanto vai custar.
```

Regra do kit: um app que faz bem várias coisas > muitos apps. O gerador de imagem, a agenda, o e-mail que você já
conectou entram como aba.

## 6. Poda (uma vez por mês)

```
Estes são os meus apps e páginas: <lista ou saída do "apps.py poda">.
Me diga quais juntar num só (com abas) e quais apagar porque eu não uso.
Não apague nada: só me dê a lista e o motivo.
```

## 7. Ser dono, não inquilino

```
Faça uma cópia completa do código deste app num arquivo HTML que eu possa guardar no meu computador,
com tudo dentro (sem depender de link). Me diga o que deixa de funcionar fora do Claude
(chamar o Claude, conectores).
```

Guarde com `python3 apps.py copia app.html --nome <app>` (cada cópia fica datada em `copias/<app>/`).
Para rodar a página fora do Claude, por link, num servidor seu: kit **Artefatos Livres**
(https://github.com/inematds/artefatos-livres).
