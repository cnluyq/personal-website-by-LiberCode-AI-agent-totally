"""
Application Configuration
"""
import os

basedir = os.path.abspath(os.path.dirname(__file__))

class Config:
    """基础配置类"""
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'your-secret-key-here'
    
    # 数据文件路径
    DATA_DIR = os.path.join(basedir, 'data')
    PROFILE_FILE = os.path.join(DATA_DIR, 'profile.json')
    PROJECTS_FILE = os.path.join(DATA_DIR, 'projects.json')
    SKILLS_FILE = os.path.join(DATA_DIR, 'skills.json')
    
    # 静态文件
    STATIC_DIR = os.path.join(basedir, 'app', 'static')
    UPLOAD_FOLDER = os.path.join(STATIC_DIR, 'uploads')
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16MB
    
    @staticmethod
    def init_app(app):
        """初始化应用配置"""
        # 确保数据目录存在
        os.makedirs(app.config['DATA_DIR'], exist_ok=True)
        os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

class DevelopmentConfig(Config):
    """开发环境配置"""
    DEBUG = True
    
class ProductionConfig(Config):
    """生产环境配置"""
    DEBUG = False
    
class TestingConfig(Config):
    """测试环境配置"""
    TESTING = True
    DEBUG = True

# 配置映射
config = {
    'development': DevelopmentConfig,
    'production': ProductionConfig,
    'testing': TestingConfig,
    'default': DevelopmentConfig
}
