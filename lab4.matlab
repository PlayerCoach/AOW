clc; clear;

problems = {@DTLZ2, @DTLZ3, @DTLZ4};
names = {'dtlz2', 'dtlz3', 'dtlz4'};

for i = 1:length(problems)
    
    platemo('algorithm', @NSGAII, 'problem', problems{i}, 'N', 100, 'M', 3, 'D', 10, 'maxFE', 10000, 'save', 100);
    
    folder = fullfile('Data', 'NSGAII');
    probName = func2str(problems{i});
    filePattern = sprintf('NSGAII_%s_M3_D10_*.mat', probName);
    files = dir(fullfile(folder, filePattern));
    
    
    [~, sortIdx] = sort([files.datenum], 'descend');
    latestFile = fullfile(folder, files(sortIdx(1)).name);
    
    loaded = load(latestFile);
    resCell = loaded.result;
    
    probObj = feval(problems{i}, 'M', 3, 'D', 10);
    
    numGens = size(resCell, 1);
    gd_hist = zeros(numGens, 1);
    igd_hist = zeros(numGens, 1);
    hv_hist = zeros(numGens, 1);
    
    for gen = 1:numGens
        pop = resCell{gen, 2}; 
        gd_hist(gen) = probObj.CalMetric('GD', pop);
        igd_hist(gen) = probObj.CalMetric('IGD', pop);
        hv_hist(gen) = probObj.CalMetric('HV', pop);
    end
    
    output_data = [(1:numGens)', gd_hist, igd_hist, hv_hist];
    output_filename = sprintf('%s_matlab_metrics.csv', names{i});
    writematrix(output_data, output_filename);
end