# Respostas — Reflexão sobre os paradigmas

**Nome:** Luíza Eduarda Nascimento de Souza
**Matrícula:** 2536476
**Observação:** Falei com o senhor no dia 30/11 sobre refazer minha atividade devido a um erro em que acabei apagando o histórico de run dos testes, por isso todos os commits foram refeitos hoje com pouca diferença de tempo!

## 1. Orientação a objetos
Quais foram as vantagens e as dificuldades de resolver o problema com classes (semanas 1 e 2)?
A vantagem é que cada coisa virou um objeto com suas regras: o Produto cuida do preço e o Carrinho cuida das quantidades. Com herança, as subclasses só mudaram a alíquota e o resto foi reaproveitado. A dificuldade foi controlar o estado, por exemplo, não deixar o carrinho alterado quando dá erro. Também precisei escrever mais código.

## 2. Programação funcional
Quais foram as vantagens e as dificuldades de resolver o problema com funções puras, sem classes e sem laços (semanas 3 e 4)?
A vantagem é que o código ficou menor e mais fácil de testar, porque a função recebe os dados e devolve o resultado, sem mexer em mais nada. A dificuldade foi trocar o for por map, filter e compreensões, e entender closures e a composição de funções, que no começo achei confusas.

## 3. Comparação
Se o governo criasse uma nova categoria de produto (por exemplo, "redução de 30%"), o que você precisaria mudar em cada versão? Qual delas seria mais fácil de alterar? Por quê?
Na versão com classes, eu criaria uma nova subclasse com a alíquota nova. Na versão funcional, eu colocaria a nova categoria no dicionário ALIQUOTAS (e na tabela do criar_calculadora). Achei a funcional mais fácil, porque é só adicionar uma linha de dados. Na de classes é preciso criar uma classe nova, mas o código antigo não muda.

## 4. Alíquota zero
Explique, com suas palavras, por que um produto da cesta básica ainda executa o método `imposto()` em vez de "pular" o cálculo.
Porque alíquota zero não é isenção. Na isenção o cálculo não acontece. Na alíquota zero o imposto ainda é calculado, só que dá zero (preço × 0%), e assim a empresa continua com o crédito dos impostos pagos antes. No código, o produto da cesta básica responde ao mesmo método imposto() dos outros e só devolve 0.0.
