# Carrossel — Pilar "Estratégia Visível"

Carrossel de 7 slides no formato 4:5 (1080×1350) para o Instagram, seguindo o
estilo dos modelos de referência:

- **Capa:** foto com texto em destaque (mesmo layout do modelo).
- **Slides internos:** fundo cheio + texto centralizado em negrito, alternando
  **bege com texto azul** e **azul com texto branco**, com tracinho coral
  separando blocos quando há duas ideias.

## Paleta

| Cor | Hex | Uso |
| --- | --- | --- |
| Bege | `#EFEBE9` | fundo claro |
| Azul royal | `#1428AD` | fundo / texto |
| Branco | `#FFFFFF` | texto sobre azul |
| Coral | `#DA4D47` | tracinho de divisão |

Fonte: **Classic / Clássica** (a grotesca neutra do Instagram). Renderizada
com **Liberation Sans Bold**, equivalente métrico livre da Arial/Helvetica.

## Slides

1. **Capa (hook):** Conteúdo é estratégia. Seu perfil precisa engajar antes de vender.
2. Antes de procurar você, a pessoa passa um tempo observando como você se comunica. E é aí que ela decide se vale a pena ou não.
3. Nessa observação, ela quer saber três coisas: se você entende o problema dela, se fala de um jeito que ela acompanha, e se passa segurança.
4. Cada post que você publica responde alguma dessas perguntas. Ou aproxima a pessoa, ou afasta. Quando se vende serviço, não existe post neutro.
5. Por isso conteúdo bom não existe só pra preencher feed. Ele conduz a pessoa por um caminho, do "não te conheço" até o "é com essa pessoa que eu quero resolver isso".
6. E esse caminho se constrói com coisas simples. Uma dúvida respondida, uma prova de que o seu trabalho funciona, um bastidor que mostra como você pensa.
7. Quando o conteúdo faz esse trabalho, a pessoa chega até você já convencida. A parte difícil já aconteceu antes de qualquer conversa.

**CTA:** Salvar.

## Legenda sugerida

> Conteúdo é estratégia. Antes de procurar você, a pessoa passa um tempo só
> observando como você se comunica — e é aí que ela decide se vale a pena.
>
> Quando se vende serviço, não existe post neutro: cada publicação ou aproxima
> ou afasta. Conteúdo bom conduz a pessoa do "não te conheço" até o "é com essa
> pessoa que eu quero resolver isso".
>
> Salva esse aqui pra lembrar disso no próximo post.

## Como gerar

```bash
pip install pillow
python3 generate.py
```

Os arquivos finais ficam em `slides/slide-1.png` … `slides/slide-7.png`.
Uma prévia em grade fica em `build/contact_sheet.png`.
