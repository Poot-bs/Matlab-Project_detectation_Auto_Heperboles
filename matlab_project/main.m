function main()
    % Main execution script for Hyperbola Detection and Interpolation
    
    % Add paths
    base_dir = fileparts(mfilename('fullpath'));
    addpath(genpath(base_dir));
    
    % Define paths
    % Assuming images are in ../images relative to matlab_project
    images_root = fullfile(base_dir, '..', 'images');
    results_root = fullfile(base_dir, 'results');
    
    folders = {'with_aug', 'without_aug'};
    
    % Initialize data structures
    detection_summary = struct('image_name', {}, 'nb_hyperboles', {});
    emr_results = struct('image_name', {}, 'hyperbole_id', {}, 'method', {}, 'EMR', {});
    all_hyperbolas_data = struct('id', {}, 'image', {}, 'points', {});
    
    fprintf('Starting processing...\n');
    
    for f = 1:length(folders)
        folder = folders{f};
        input_dir = fullfile(images_root, folder);
        output_dir = fullfile(results_root, folder);
        ensure_dir(output_dir);
        
        if ~exist(input_dir, 'dir')
            fprintf('Warning: Input directory not found: %s\n', input_dir);
            continue;
        end
        
        image_files = get_image_files(input_dir);
        
        for i = 1:length(image_files)
            img_path = fullfile(image_files(i).folder, image_files(i).name);
            img_name = image_files(i).name;
            fprintf('Processing %s/%s...\n', folder, img_name);
            
            % 1. Detection
            hyperbolas = detect_hyperbolas(img_path);
            nb_hyperboles = length(hyperbolas);
            
            detection_summary(end+1).image_name = img_name;
            detection_summary(end).nb_hyperboles = nb_hyperboles;
            
            % Save annotated image
            if nb_hyperboles > 0
                draw_hyperbolas(img_path, hyperbolas, fullfile(output_dir, img_name));
            end
            
            % Process each hyperbola
            for h_idx = 1:nb_hyperboles
                hyp_points = hyperbolas{h_idx};
                hyp_id = sprintf('%s_hyperbole_%d', img_name(1:end-4), h_idx);
                
                % Save coordinates (for JSON later)
                all_hyperbolas_data(end+1).id = hyp_id;
                all_hyperbolas_data(end).image = img_name;
                all_hyperbolas_data(end).points = hyp_points;
                
                % 2. Interpolation
                interp_results = perform_interpolation(hyp_points);
                
                % Save interpolation plot
                interp_output_dir = fullfile(results_root, 'interpolation');
                ensure_dir(interp_output_dir);
                plot_path = fullfile(interp_output_dir, sprintf('%s_interpolation.png', hyp_id));
                plot_interpolation(hyp_points, interp_results, plot_path);
                
                % 3. Compute EMR
                methods = {'Linear', 'Polynomial', 'Spline'};
                for m = 1:length(methods)
                    method = methods{m};
                    emr = compute_emr_for_method(hyp_points, method);
                    
                    emr_results(end+1).image_name = img_name;
                    emr_results(end).hyperbole_id = hyp_id;
                    emr_results(end).method = method;
                    emr_results(end).EMR = emr;
                end
            end
        end
    end
    
    % Save Detection Summary
    save_csv(detection_summary, fullfile(results_root, 'detection_summary.csv'), {'image_name', 'nb_hyperboles'});
    
    % Save Hyperbolas Coordinates (JSON)
    json_str = jsonencode(all_hyperbolas_data);
    fid = fopen(fullfile(results_root, 'hyperbolas_coordinates.json'), 'w');
    if fid ~= -1
        fprintf(fid, '%s', json_str);
        fclose(fid);
    end
    
    % Save EMR Results
    save_csv(emr_results, fullfile(results_root, 'emr_results.csv'), {'image_name', 'hyperbole_id', 'method', 'EMR'});
    
    % Compute and Save Average EMR
    avg_emr = compute_average_emr(emr_results);
    save_csv(avg_emr, fullfile(results_root, 'average_emr.csv'), {'method', 'EMR_moyenne'});
    
    fprintf('Processing complete. Results saved in ''results/'' folder.\n');
end
