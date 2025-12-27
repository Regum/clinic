// Подключаемся к базе данных admin для аутентификации
db = db.getSiblingDB('admin');

// Создаем пользователя администратора (если еще не создан)
if (!db.getUser('root')) {
    db.createUser({
        user: 'root',
        pwd: 'example',
        roles: [
            { role: 'root', db: 'admin' },
            { role: 'readWriteAnyDatabase', db: 'admin' }
        ]
    });
} else {
    print('✓ Пользователь root уже существует');
}

// Создаем пользователя для приложения
db = db.getSiblingDB('admin');
if (!db.getUser('clinic_user')) {
    db.createUser({
        user: 'clinic_user',
        pwd: 'clinic_password',
        roles: [
            { role: 'readWrite', db: 'clinic_db' },
            { role: 'dbAdmin', db: 'clinic_db' }
        ]
    });
} else {
    print('✓ Пользователь clinic_user уже существует');
}

// Переключаемся на базу данных приложения
db = db.getSiblingDB('clinic_db');

// Создаем коллекции
const collections = [
    'patients',
    'doctors',
    'appointments',
    'medical_records',
    'departments',
    'schedules',
    'users',
    'audit_logs'
];

collections.forEach(collectionName => {
    if (!db.getCollectionNames().includes(collectionName)) {
        db.createCollection(collectionName);
    } else {
        print('✓ Коллекция ' + collectionName + ' уже существует');
    }
});

// Создаем индексы для пациентов
db.patients.createIndex({ "email": 1 }, { unique: true, sparse: true });
db.patients.createIndex({ "phone": 1 }, { unique: true, sparse: true });
db.patients.createIndex({ "last_name": 1, "first_name": 1 });
db.patients.createIndex({ "created_at": -1 });


// Создаем индексы для врачей
db.doctors.createIndex({ "email": 1 }, { unique: true });
db.doctors.createIndex({ "department_id": 1 });
db.doctors.createIndex({ "specialization": 1 });
db.doctors.createIndex({ "is_active": 1 });


// Создаем индексы для записей на прием
db.appointments.createIndex({ "patient_id": 1 });
db.appointments.createIndex({ "doctor_id": 1 });
db.appointments.createIndex({ "appointment_date": 1 });
db.appointments.createIndex({ "status": 1 });
db.appointments.createIndex({
    "appointment_date": 1,
    "doctor_id": 1,
    "time_slot": 1
}, { unique: true });

// Создаем индексы для медицинских карт
db.medical_records.createIndex({ "patient_id": 1 });
db.medical_records.createIndex({ "doctor_id": 1 });
db.medical_records.createIndex({ "visit_date": -1 });
db.medical_records.createIndex({
    "patient_id": 1,
    "visit_date": -1
});

// Создаем индексы для пользователей системы
db.users.createIndex({ "username": 1 }, { unique: true });
db.users.createIndex({ "email": 1 }, { unique: true });
db.users.createIndex({ "role": 1 });
db.users.createIndex({ "is_active": 1 });

// Создаем тестовые данные (только для разработки)
const isDevelopment = true; // Можно задать через переменную окружения

if (isDevelopment) {
    // Тестовые отделения
    const departments = [
        {
            _id: new ObjectId(),
            name: "Терапия",
            description: "Общая терапия и диагностика",
            floor: 1,
            room: "101",
            created_at: new Date(),
            updated_at: new Date()
        },
        {
            _id: new ObjectId(),
            name: "Хирургия",
            description: "Плановые и экстренные операции",
            floor: 2,
            room: "201",
            created_at: new Date(),
            updated_at: new Date()
        },
        {
            _id: new ObjectId(),
            name: "Педиатрия",
            description: "Лечение детей",
            floor: 1,
            room: "102",
            created_at: new Date(),
            updated_at: new Date()
        }
    ];

    departments.forEach(dept => {
        if (db.departments.countDocuments({ name: dept.name }) === 0) {
            db.departments.insertOne(dept);
        }
    });

    // Тестовые врачи
    const therapyDept = db.departments.findOne({ name: "Терапия" });
    const surgeryDept = db.departments.findOne({ name: "Хирургия" });
    const doctors = [
        {
            _id: new ObjectId(),
            first_name: "Иван",
            last_name: "Петров",
            middle_name: "Сергеевич",
            specialization: "Терапевт",
            qualification: "Высшая категория",
            experience_years: 15,
            department_id: therapyDept ? therapyDept._id : null,
            email: "doctor1@clinic.com",
            phone: "+7 999 111-11-11",
            schedule: {
                monday: { start: "09:00", end: "18:00" },
                tuesday: { start: "09:00", end: "18:00" },
                wednesday: { start: "09:00", end: "18:00" },
                thursday: { start: "09:00", end: "18:00" },
                friday: { start: "09:00", end: "16:00" }
            },
            is_active: true,
            created_at: new Date(),
            updated_at: new Date()
        },
        {
            _id: new ObjectId(),
            first_name: "Мария",
            last_name: "Сидорова",
            middle_name: "Ивановна",
            specialization: "Хирург",
            qualification: "Первая категория",
            experience_years: 10,
            department_id: surgeryDept ? surgeryDept._id : null,
            email: "doctor2@clinic.com",
            phone: "+7 999 222-22-22",
            schedule: {
                monday: { start: "10:00", end: "19:00" },
                tuesday: { start: "10:00", end: "19:00" },
                wednesday: { start: "08:00", end: "17:00" },
                friday: { start: "08:00", end: "17:00" }
            },
            is_active: true,
            created_at: new Date(),
            updated_at: new Date()
        }
    ];

    doctors.forEach(doctor => {
        if (db.doctors.countDocuments({ email: doctor.email }) === 0) {
            db.doctors.insertOne(doctor);
        }
    });
    // Тестовый администратор системы
    const adminUser = {
        _id: new ObjectId(),
        username: "admin",
        email: "admin@clinic.com",
        password_hash: "$2b$12$EixZaYVK1fsbw1ZfbX3OXePaWxn96p36WQoeG6Lruj3vjPGga31lW", // password: admin123
        first_name: "Администратор",
        last_name: "Системы",
        role: "admin",
        is_active: true,
        created_at: new Date(),
        updated_at: new Date()
    };

    if (db.users.countDocuments({ username: "admin" }) === 0) {
        db.users.insertOne(adminUser);
    }
}

// Представление для активных врачей
db.createView(
    "active_doctors",
    "doctors",
    [
        { $match: { is_active: true } },
        {
            $lookup: {
                from: "departments",
                localField: "department_id",
                foreignField: "_id",
                as: "department"
            }
        },
        { $unwind: { path: "$department", preserveNullAndEmptyArrays: true } },
        {
            $project: {
                full_name: { $concat: ["$last_name", " ", "$first_name", " ", "$middle_name"] },
                specialization: 1,
                qualification: 1,
                department_name: "$department.name",
                email: 1,
                phone: 1,
                schedule: 1
            }
        }
    ]
);

// Представление для статистики пациентов по месяцам
db.createView(
    "patients_monthly_stats",
    "patients",
    [
        {
            $group: {
                _id: {
                    year: { $year: "$created_at" },
                    month: { $month: "$created_at" }
                },
                count: { $sum: 1 },
                average_age: { $avg: "$age" }
            }
        },
        { $sort: { "_id.year": -1, "_id.month": -1 } }
    ]
);