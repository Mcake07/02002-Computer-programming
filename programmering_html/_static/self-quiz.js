function checkQuiz(btn, answers) {
    btn.disabled = true;
    quiz_div = btn.closest('.quiz');
    var question, answer, i, j, all_correct, score = 0;

    for (i = 0; i < answers.length; i++) {
        question = document.getElementsByName('q' + i);
        question = quiz_div.querySelectorAll('input[name="q' + i + '"]');
        answer = answers[i].toString(2).padStart(question.length, '0');
        all_correct = true;
        let false_positive = 0;
        let false_negative = 0;
        for (j = 0; j < question.length; j++) {
            question[j].disabled = true;
            if (question[j].checked != answer[j]) {
                all_correct = false;
                if (!question[j].checked && answer[j]) {
                    false_negative++;
                } else {
                    false_positive++;
                }
            }
        }
        var feedback = quiz_div.querySelector('#feedback-q' + i);
        if (all_correct) {
            score++;
            feedback.innerHTML = "Correct!";
            feedback.className = "feedback correct";
        } else {
            if (question[0].type == 'radio') {
                feedback.innerHTML = "You didn't select the correct answer.";
            } else {
                feedback.innerHTML = "You ";
                if (false_negative > 0) {
                    feedback.innerHTML += `missed ${false_negative} correct answer${false_negative > 1 ? "s" : ""}`;
                }
                if (false_positive > 0) {
                    if (false_negative > 0) {feedback.innerHTML += " and ";}
                    feedback.innerHTML += `selected ${false_positive} incorrect answer${false_positive > 1 ? "s" : ""}`;
                }
                feedback.innerHTML += ".";
            }
            feedback.className = "feedback incorrect";
        }
    }
    var feedbackDiv = quiz_div.querySelector('#quiz-feedback');
    feedbackDiv.innerHTML = "You scored " + score + " out of " + answers.length;
    //alert("You scored " + score + " out of " + answers.length);
}
function resetQuiz(btn) {
    btn.previousElementSibling.disabled = false;
    var quiz_div = btn.closest('.quiz');

    var inputs = quiz_div.querySelectorAll('input');
    inputs.forEach(input => {
        input.disabled = false;
        input.checked = false;
    });

    var feedbacks = quiz_div.querySelectorAll('.feedback');
    feedbacks.forEach(feedback => {
        feedback.innerHTML = '';
        feedback.className = 'feedback';
    });
}