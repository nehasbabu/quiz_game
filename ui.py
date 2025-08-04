import time
from tkinter import *
THEME_COLOR = "#375362"
from quiz_brain import QuizBrain
class QuizInterface:
    def __init__(self,quiz_brain : QuizBrain):#to tell which type is preferred
        self.quiz=quiz_brain
        self.window=Tk()
        self.window.title("Quizzler")
        self.window.config(bg=THEME_COLOR,padx=20,pady=20)
        self.canva=Canvas(height=250,width=300,bg="white")
        self.question_text=self.canva.create_text(150,
                                                  125,
                                                  width=280,#slightly less than the width of canvas so that it can go to next line
                                                  text="hello",
                                                  font=("Arial",20,"italic"),
                                                  fill=THEME_COLOR)
        self.canva.grid(row=1,columnspan=2,column=0,pady=50)
        self.score=Label(text=f"Score: {self.quiz.score}",fg="white",bg=THEME_COLOR)
        self.score.grid(row=0,column=1)
        self.wim=PhotoImage(file="images/false.png")
        self.tim=PhotoImage(file="images/true.png")
        self.tick=Button(image=self.tim,highlightthickness=0,command=self.tick_command)
        self.wrong=Button(image=self.wim,highlightthickness=0,command=self.wrong_command)
        self.tick.grid(row=2,column=0)
        self.wrong.grid(row=2, column=1)
        self.get_next_question()
        self.window.mainloop()
    def get_next_question(self):
        self.canva.config(bg="white")
        if self.quiz.still_has_questions():
            self.score.config(text=f"Score: {self.quiz.score}")
            self.canva.config(bg="white")
            self.canva.itemconfig(self.question_text,text=self.quiz.next_question())
        else:
            self.canva.itemconfig(self.question_text,text="You have reached the end of the quiz")
            self.tick.config(state="disabled")
            self.wrong.config(state="disabled")
    def tick_command(self):
        self.button(self.quiz.check_answer("True"))
    def wrong_command(self):
        self.button(self.quiz.check_answer("False"))
    def button(self,ans):
        if ans:
            self.canva.config(bg="green")
        else:
            self.canva.config(bg="red")
        self.window.after(1000,self.get_next_question)

