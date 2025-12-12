function save_csv(data, filepath, headers)
    % Saves a struct array or cell array to CSV
    
    fid = fopen(filepath, 'w');
    
    % Write headers
    fprintf(fid, '%s', headers{1});
    for i = 2:length(headers)
        fprintf(fid, ',%s', headers{i});
    end
    fprintf(fid, '\n');
    
    % Write data
    if isstruct(data)
        fields = fieldnames(data);
        for i = 1:length(data)
            for j = 1:length(fields)
                val = data(i).(fields{j});
                if isnumeric(val)
                    fprintf(fid, '%f', val);
                else
                    fprintf(fid, '%s', char(val));
                end
                if j < length(fields)
                    fprintf(fid, ',');
                else
                    fprintf(fid, '\n');
                end
            end
        end
    end
    
    fclose(fid);
end
