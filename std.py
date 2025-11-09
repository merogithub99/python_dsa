class GradeCheck:
  def __init__(self,name):
    self.name=name
    self._grade =0


  def get_grade(self):
    return self._grade
  
  def set_grade(self,grade):
    if 0<=grade<=100:
      self._grade=grade
    else:
      print("grade must be betwn 0 and 100")

  def get_status(self):
    if self._grade>=60:
      print("passed")
    else:
      print("failed")


g1=GradeCheck("Ram")
g1.set_grade(67)
print(g1.get_grade())
g1.get_status()

  