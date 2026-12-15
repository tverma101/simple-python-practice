function isValidGrade(grade) {
  if (grade < 0 || grade > 100) {
    return false;
  }
  return true;
}
function allGradesValid(g1, g2, g3) {
  return isValidGrade(g1) && isValidGrade(g2) && isValidGrade(g3);
}
function calculateAverage(g1, g2, g3) {
  return (g1 + g2 + g3) / 3;
}
function getLetterGrade(average) {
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
function getPassStatus(letter) {
  if (letter === "F") {
    return "Fail";
  }
  return "Pass";
}
function getResultMessage(status) {
  if (status === "Pass") {
    return "You passed. You can go to Disney World!";
  }
  return "You failed. You must go to summer school.";
}
function getSummerSchoolClasses(average, status) {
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
module.exports = { isValidGrade, allGradesValid, calculateAverage, getLetterGrade, getPassStatus, getResultMessage, getSummerSchoolClasses };
