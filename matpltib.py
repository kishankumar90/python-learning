
import matplotlib.pylab as plt

student=["kishan","neha","mohit","sam"]
marks= [90,92,89,99]

plt.title("matpltib ")
plt.xlabel("student names")
plt.ylabel("marks")

plt.legend()
plt.subplot(2,2,4)
plt.bar(student, marks)

plt.yticks(rotation=120)
plt.scatter(student, marks)
plt.tight_layout()

plt.pie(marks,labels=student, autopct="%1.1f%%")
plt.plot(student,marks, marker="o", label="marks")
plt.grid(True)

plt.show()

