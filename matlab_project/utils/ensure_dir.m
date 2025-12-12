function ensure_dir(directory)
    % Ensures that a directory exists
    if ~exist(directory, 'dir')
        mkdir(directory);
    end
end
