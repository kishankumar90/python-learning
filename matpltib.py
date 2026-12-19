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

# # ..............................................................................
# import matplotlib.pylab as mat
# subject=["maths","chemistry","python","english","design"]
# marks=[85,86,90,92,82]
# mat.figure(figsize=(10,8))
# mat. title(".....GRAPH , BARCHAT AND PIECHART.... ")


# mat.subplot(2,2,2)
# mat.title("..graph..")
# mat.plot(subject, marks, marker="o", label="marks")
# mat.xlabel("subject")
# mat.ylabel("marks")
# mat.grid(True)
# mat.legend()

# mat.subplot(2,2,3)
# mat.bar(subject,marks)
# mat.title("bar chat")
# mat.xlabel("subject")
# mat.ylabel("marks")

# # mat.subplot(2,2,1)
# # mat.title("pie chart")
# # mat.pie(marks,labels=subject,autopct="%1.1f%%")


# # mat.subplot(2,2,4)
# # mat.scatter(subject,marks)
# # mat.title("scatter plot")
# # mat.xlabel("subject")
# # mat.ylabel("marks")

# mat.hist(marks , bins=5)
# mat.title("marks ditribution")
# mat.xlabel("subject")
# mat.ylabel("marks")

# mat.tight_layout()
# mat.show()

# import numpy as np
# import matplotlib.pylab as mat
# x= np.array([1,2,3,4,5,6])
# y=x*2
# mat.plot(x,y)
# mat.title(".......")
# mat.xlabel("x value")
# mat.ylabel("y label")
# mat. show()