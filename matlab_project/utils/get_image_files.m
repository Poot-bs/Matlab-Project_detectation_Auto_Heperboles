function files = get_image_files(directory)
    % Returns a list of image files in the directory
    extensions = {'*.png', '*.jpg', '*.jpeg', '*.bmp', '*.tiff'};
    files = [];
    for i = 1:length(extensions)
        f = dir(fullfile(directory, extensions{i}));
        if isempty(files)
            files = f;
        else
            files = [files; f];
        end
    end
end
