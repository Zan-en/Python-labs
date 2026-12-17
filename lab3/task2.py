import numpy as np

rng = np.random.default_rng(42)

students = [f"Студент_{i:02d}" for i in range(1, 23)]
subjects = ["Матан", "Физика", "Программирование", "Теория вероятностей", "Английский"]

grades = rng.integers(3, 11, size=(len(students), len(subjects)))

student_means = grades.mean(axis=1)

sorted_desc = np.argsort(student_means)[::-1]
sorted_asc = np.argsort(student_means)

top_idx = sorted_desc[:3]
bottom_idx = sorted_asc[:3]

subject_means = grades.mean(axis=0)

easiest_idx = int(np.argmax(subject_means))
hardest_idx = int(np.argmin(subject_means))

scholarship_fund = 5000.0
threshold = 6.0
eligible_mask = student_means >= threshold

if np.any(eligible_mask):
    weights = np.where(eligible_mask, student_means, 0.0)
    stipends = scholarship_fund * (weights / weights.sum())
else:
    stipends = np.zeros_like(student_means)

lines = ["=== ТАБЛИЦА ОЦЕНОК ==="]
header = f"{'Студент':<13} " + " ".join(f"{s[:6]:>6}" for s in subjects) + f" {'Ср.балл':>7} {'Стип.':>8}"
lines.append(header)
for i, name in enumerate(students):
    row_str = " ".join(f"{val:>6d}" for val in grades[i])
    lines.append(f"{name:<13} {row_str} {student_means[i]:>7.2f} {stipends[i]:>8.2f}")

lines.append("\n=== ЛУЧШИЕ И ХУДШИЕ СТУДЕНТЫ ===")
lines.append("Лучшие:")
for idx in top_idx:
    lines.append(f"  {students[idx]} — {student_means[idx]:.2f}")
lines.append("Худшие:")
for idx in bottom_idx:
    lines.append(f"  {students[idx]} — {student_means[idx]:.2f}")

lines.append("\n=== СРЕДНИЙ БАЛЛ ПО ПРЕДМЕТАМ ===")
for subj, mean_val in zip(subjects, subject_means):
    lines.append(f"  {subj:<22}: {mean_val:.2f}")

lines.append(
    f"\nСамая простая дисциплина: {subjects[easiest_idx]} "
    f"(средний балл: {subject_means[easiest_idx]:.2f})"
)
lines.append(
    f"Самая сложная дисциплина: {subjects[hardest_idx]} "
    f"(средний балл: {subject_means[hardest_idx]:.2f})"
)

lines.append("\n=== РАСПРЕДЕЛЕНИЕ СТИПЕНДИИ ===")
lines.append(f"Общий фонд: {scholarship_fund:.2f} | Проходной средний балл: {threshold:.2f}")
for i, name in enumerate(students):
    if stipends[i] > 0:
        lines.append(f"  {name} (ср. {student_means[i]:.2f}): {stipends[i]:.2f}")

result_text = "\n".join(lines)
print(result_text)

with open("lab3/analytics_grades.txt", "w", encoding="utf-8") as f:
    f.write(result_text)