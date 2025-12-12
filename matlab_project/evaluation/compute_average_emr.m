function avg_emr = compute_average_emr(emr_results)
    % emr_results is a struct array with fields: image_name, hyperbole_id, method, EMR
    
    if isempty(emr_results)
        avg_emr = [];
        return;
    end
    
    methods = unique({emr_results.method});
    avg_emr = struct('method', {}, 'EMR_moyenne', {});
    
    for i = 1:length(methods)
        m = methods{i};
        % Filter by method
        mask = strcmp({emr_results.method}, m);
        vals = [emr_results(mask).EMR];
        
        avg_emr(i).method = m;
        avg_emr(i).EMR_moyenne = mean(vals);
    end
end
