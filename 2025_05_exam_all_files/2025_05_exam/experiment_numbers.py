def experiment_numbers(experiments):
    output = {}
    for experiment in experiments:
        experiment_name, experiment_number = experiment.split('-')
        output[experiment_name] = 0
    for experiment in experiments:
        experiment_name, experiment_number = experiment.split('-')
        experiment_number = int(experiment_number)
        if output[experiment_name] < experiment_number: output[experiment_name] = experiment_number
    return output