-- MariaDB 관리자(root 등) 계정에서 실행
-- student 계정이 이미 생성되어 있는 경우에 사용합니다.
CREATE DATABASE IF NOT EXISTS fsi_db
    CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

GRANT ALL PRIVILEGES ON fsi_db.* TO 'student'@'localhost';
SHOW GRANTS FOR 'student'@'localhost';

-- student가 없다면 관리자가 별도로 생성하고 비밀번호를 설정하세요.
-- 실제 비밀번호를 이 파일이나 GitHub에 기록하지 마세요.
-- 기존 fsi_db의 분석 테이블은 삭제하지 않습니다.
