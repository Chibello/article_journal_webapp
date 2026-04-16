from django.core.files.storage import FileSystemStorage

# Custom file storage to organize by volume
class VolumeBasedFileSystemStorage(FileSystemStorage):
    def get_folder_name(self, instance, filename):
        if hasattr(instance, 'issue') and instance.issue:
            return f"articles/{instance.issue.volume_folder_name()}/{self.field_path}/"
        return f"articles/{self.field_path}/"
    
    def path(self, name):
        return super().path(name)
