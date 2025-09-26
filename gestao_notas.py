# Lista vazia para receber as notas do aluno
nota_aluno = []

# Loop de repetição para pedir as 4 notas do aluno
for c in range(1, 5):
  nota = float(input(f"Digite a {c}° nota: "))
  # Usando append para adicionar as notas a lista vazia
  nota_aluno.append(nota)

# Calculo da média usando funções built-in sum() e len()
media = (sum(nota_aluno) / len(nota_aluno))

# A estrutura condicional if e else é usada para saber se o aluno foi aprovado ou reprovado
# O relátorio mostra as notas do aluno, sua média e por fim sua situação
print(f"\nAs notas do aluno(a) foram: {nota_aluno} \nSua média foi: {media} \nSua situação é {'Reprovado(a)' if media < 7 else 'Aprovado(a)'}")