package main

func isValidGrade(grade int) bool {
	if grade < 0 || grade > 100 {
		return false
	}
	return true
}

func allGradesValid(grade1 int, grade2 int, grade3 int) bool {
	return isValidGrade(grade1) && isValidGrade(grade2) && isValidGrade(grade3)
}

func calculateAverage(grade1 int, grade2 int, grade3 int) float64 {
	return float64(grade1+grade2+grade3) / 3
}

func getLetterGrade(average float64) string {
	if average > 89 {
		return "A"
	} else if average > 79 {
		return "B"
	} else if average > 69 {
		return "C"
	} else if average > 59 {
		return "D"
	}
	return "F"
}

func getPassStatus(letterGrade string) string {
	if letterGrade == "F" {
		return "Fail"
	}
	return "Pass"
}

func getResultMessage(status string) string {
	if status == "Pass" {
		return "You passed. You can go to Disney World!"
	}
	return "You failed. You must go to summer school."
}

func getSummerSchoolClasses(average float64, status string) int {
	if status == "Pass" {
		return 0
	} else if average > 49 {
		return 1
	} else if average > 39 {
		return 2
	} else if average > 29 {
		return 3
	}
	return 4
}
