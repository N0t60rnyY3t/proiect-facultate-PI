import torch
from batchgenerators.utilities.file_and_folder_operations import join
from nnunetv2.training.nnUNetTrainer.nnUNetTrainer import nnUNetTrainer

torch.backends.cudnn.benchmark = False

class nnUNetTrainer_AutoSave(nnUNetTrainer):
    def __init__(self, plans: dict, configuration: str, fold: int, dataset_json: dict,
                 device: torch.device = torch.device('cuda')):
        
        super().__init__(
            plans=plans,
            configuration=configuration,
            fold=fold,
            dataset_json=dataset_json,
            device=device
        )

        self.num_epochs = 300
        self.save_custom_every_n_epochs = 10


    def on_train_start(self):
        # REPARARE LOGGER: Căutăm dicționarul corect (ascuns în local_logger)
        if hasattr(self, 'logger'):
            log_dict = None
            if hasattr(self.logger, 'my_fantastic_logging'):
                log_dict = self.logger.my_fantastic_logging
            elif hasattr(self.logger, 'local_logger') and hasattr(self.logger.local_logger, 'my_fantastic_logging'):
                log_dict = self.logger.local_logger.my_fantastic_logging
            
            if log_dict is not None:
                # Completăm golurile din istoric pentru a sincroniza lungimea listei cu self.current_epoch
                for key, val_list in log_dict.items():
                    while len(val_list) < self.current_epoch:
                        val_list.append(val_list[-1] if len(val_list) > 0 else 0.0)
        
        super().on_train_start()

    def on_epoch_end(self):
        super().on_epoch_end()
        if self.current_epoch > 0 and self.current_epoch % self.save_custom_every_n_epochs == 0:
            checkpoint_name = join(self.output_folder, f'checkpoint_epoch_{self.current_epoch}.pth')
            self.print_to_log_file(f"+++ [AUTO-SAVE LOCAL] Epoca {self.current_epoch}. Salvez backup: {checkpoint_name} +++")
            self.save_checkpoint(checkpoint_name)