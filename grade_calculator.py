#take student's name and marks, and validate there gradings.
#grading logic: A: 90-100, B: 80-89, C: 70-79, D: 60-69, F: 0-59
def printmsg(marks, grade, msg):
  print(f"📊 RESULT OF {name}: \nMArks: {marks}/100\nGrade: {grade}\n{msg}\n\n")


print("\n---\nStudent Grade Calculator.\n\n ")
while True:
  name = input("Enter Student Name: ")
  if name.lower() == 'exit':
    break
  try:
    marks = int(input("Enter student marks (0-100): "))
    if marks<=100 and marks>=90:
      printmsg(marks,'A','THE BEST!!. Keep it up!!')
    elif marks<=89 and marks>=80:
      printmsg(marks,'B','Very Good!!. Keep it up!!')
    elif marks<=79 and marks>=70:
      printmsg(marks,'C','Nice!!. Keep it up!!')
    elif marks<=69 and marks>=60:
      printmsg(marks,'D','Good. Keep it up!!')
    elif marks<=59 and marks>=0:
      printmsg(marks,'F','OHOH.. FAILED.. Better Luck Nxt Time')
    else:
      print("ALERT!!.. \nplease enter marks Only between 0 - 100\n\n")
  except ValueError:
    print("Invalid marks. please Entry only Numerial value only.!!\n\n")