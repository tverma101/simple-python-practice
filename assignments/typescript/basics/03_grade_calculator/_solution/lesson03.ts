function getStudentName(): string {
  return "";
}

function getGrade(prompt: string): number {
  return 0;
}

function isValidGrade(grade: number): boolean {
  if (grade < 0 || grade > 100) {
    return false;
  }
  return true;
}

function allGradesValid(grade1: number, grade2: number, grade3: number): boolean {
  return isValidGrade(grade1) && isValidGrade(grade2) && isValidGrade(grade3);
}

function calculateAverage(grade1: number, grade2: number, grade3: number): number {
  return (grade1 + grade2 + grade3) / 3;
}

function getLetterGrade(average: number): string {
  if (average > 89) {
    return "A";
  } else if (average > 79) {
    return "B";
  } else if (average > 69) {
    return "C";
  } else if (average > 59) {
    return "D";
  }
  return "F";
}

function getPassStatus(letterGrade: string): string {
  if (letterGrade === "F") {
    return "Fail";
  }
  return "Pass";
}

function getResultMessage(status: string): string {
  if (status === "Pass") {
    return "You passed. You can go to Disney World!";
  }
  return "You failed. You must go to summer school.";
}

function getSummerSchoolClasses(average: number, status: string): number {
  if (status === "Pass") {
    return 0;
  } else if (average > 49) {
    return 1;
  } else if (average > 39) {
    return 2;
  } else if (average > 29) {
    return 3;
  }
  return 4;
}

function printReport(name: string, grade1: number, grade2: number, grade3: number, average: number, letterGrade: string, status: string, resultMessage: string, summerClasses: number): void {
  console.log();
  console.log("===== Final Grade Report =====");
  console.log(`Student: ${name}`);
  console.log(`Grade 1: ${grade1}`);
  console.log(`Grade 2: ${grade2}`);
  console.log(`Grade 3: ${grade3}`);
  console.log(`Average: ${average}`);
  console.log(`Letter Grade: ${letterGrade}`);
  console.log(`Status: ${status}`);
  console.log(`Result: ${resultMessage}`);
  console.log(`Summer School Classes Required: ${summerClasses}`);
  console.log("==============================");
}

function main(): void {
  const name: string = getStudentName();
  const grade1: number = getGrade("Enter grade 1: ");
  const grade2: number = getGrade("Enter grade 2: ");
  const grade3: number = getGrade("Enter grade 3: ");
  if (allGradesValid(grade1, grade2, grade3)) {
    const average: number = calculateAverage(grade1, grade2, grade3);
    const letterGrade: string = getLetterGrade(average);
    const status: string = getPassStatus(letterGrade);
    const resultMessage: string = getResultMessage(status);
    const summerClasses: number = getSummerSchoolClasses(average, status);
    printReport(name, grade1, grade2, grade3, average, letterGrade, status, resultMessage, summerClasses);
  } else {
    console.log("Invalid grade. Grades must be from 0 to 100.");
  }
}

module.exports = { getStudentName, getGrade, isValidGrade, allGradesValid, calculateAverage, getLetterGrade, getPassStatus, getResultMessage, getSummerSchoolClasses, printReport, main };
